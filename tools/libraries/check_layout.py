#!/usr/bin/env python3
"""Validate the current component folder convention and draft/complete status."""
import argparse
from pathlib import Path
import re
import sys
import subprocess
import json
from zipfile import is_zipfile

from lxml import etree

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.completeness import check as coverage
from tools.libraries.check import Inspector, Invalid, digest, strict
from tools.libraries.library_report import emit
from tools.libraries.manage import library_root
from tools.libraries import semantic_contract

SLUG = r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*'
INDEX_PATH = re.compile(rf'components/({SLUG})/component\.json')
SOURCES = {
    ('domains', 'interface'): 'interface.json',
    ('domains', 'behavior'): 'behavior.scxml',
    ('domains', 'visual', 'css'): 'layout.css',
    ('domains', 'visual', 'tokens'): '../../tokens.json',
    ('domains', 'accessibility', 'html'): 'accessibility.html',
    ('domains', 'accessibility', 'rules'): 'accessibility.rules.json',
    ('stories',): 'stories.json',
    ('ux',): 'ux.json',
}


def inventory(folder, files, directories=()):
    present = set()
    for entry in folder.iterdir():
        if not entry.is_symlink():
            if entry.name in files and entry.is_file():
                present.add(entry.name)
                continue
            if entry.name in directories and entry.is_dir():
                continue
        raise Invalid('UNEXPECTED_COMPONENT_ENTRY', entry)
    return present


def check_preview(folder, files, validation):
    fig = folder.name + '.fig'
    expected = {fig, 'preview.png', 'preview-check.json'}
    if not (files | validation) & expected:
        return
    if missing := expected - (files | validation):
        raise Invalid('PREVIEW_FILES_MISSING', ', '.join(sorted(missing)))
    outputs = strict(folder / 'validation/preview-check.json').get('outputs')
    expected_outputs = {name: digest(folder / name) for name in (fig, 'preview.png')}
    if outputs != expected_outputs:
        raise Invalid('PREVIEW_HASH_MISMATCH', folder)
    with (folder / 'preview.png').open('rb') as preview:
        is_png = preview.read(8) == b'\x89PNG\r\n\x1a\n'
    if not is_png or not is_zipfile(folder / fig):
        raise Invalid('PREVIEW_FILE_FORMAT_INVALID', folder)


def component_layout(repo, library, root, ref):
    pair_result = None
    folder = (root / ref).parent
    design = {folder.name + '.fig', 'preview.png'}
    local_sources = set(SOURCES.values()) - {'../../tokens.json'}
    files = inventory(folder, local_sources | design | {'component.json', 'README.md'}, {'validation', 'figma', 'work'})
    component = strict(folder / 'component.json')
    status = component.get('status')
    if status not in ('draft', 'complete'):
        raise Invalid('COMPONENT_STATUS_INVALID', 'Use draft or complete')

    domains = component['domains']
    if isinstance(domains.get('accessibility'), str):
        domains['accessibility'] = {'html': domains['accessibility']}
    for keys, expected in SOURCES.items():
        value = component
        for key in keys[:-1]:
            value = value.get(key, {})
        bound = keys[-1] in value
        if bound and value[keys[-1]] != expected:
            raise Invalid('COMPONENT_SOURCE_NAME_INVALID', f'{".".join(keys)} must reference {expected}')
        if expected in files and not bound:
            raise Invalid('COMPONENT_SOURCE_UNBOUND', expected)

    validation_dir = folder / 'validation'
    record = validation_dir / 'completeness.json'
    if not validation_dir.is_dir() or not record.is_file():
        raise Invalid('COMPLETENESS_RECORD_MISSING', record)
    validation = inventory(validation_dir, {'completeness.json', 'preview-check.json'}, {'history'})
    history = validation_dir / 'history'
    if history.is_dir():
        names = {entry.name for entry in history.iterdir() if re.fullmatch(r'completeness-v[1-9][0-9]*\.json', entry.name)}
        for name in inventory(history, names):
            strict(history / name)
    figma_dir = folder / 'figma'
    if figma_dir.is_dir():
        for name in inventory(figma_dir, {'figma-observations.json', 'source-specimens.json', 'traceability.json'}):
            strict(figma_dir / name)
    check_preview(folder, files, validation)
    try:
        semantic = semantic_contract.inspect(folder, component, root)
    except semantic_contract.SemanticError as error:
        raise Invalid(error.code, str(error))

    data = strict(record)
    if data.get('componentId') != component['id'] or data.get('componentSha256') != digest(folder / 'component.json'):
        raise Invalid('ACTIVE_COMPLETENESS_RECORD_STALE', record)
    result = coverage.inspect(repo, library, ref, record)
    if result['overall'] == 'BLOCKED':
        raise Invalid('COMPLETENESS_RECORD_INVALID', result['errors'])
    if status == 'complete' and result['overall'] != 'COVERAGE_RECORDED':
        raise Invalid('INCOMPLETE_COMPONENT_MUST_BE_DRAFT', ', '.join(row['id'] for row in result['questions']))
    if status == 'complete' and 'preview.png' not in files:
        raise Invalid('COMPLETE_PREVIEW_REQUIRED', 'complete requires preview.png and the bound FIG/preview-check.json bundle')
    if status == 'complete':
        preview_record = folder / 'validation/preview-check.json'
        pairing = strict(preview_record).get('themePairing')
        if not isinstance(pairing, dict) or pairing.get('format') != 'light-dark-pairs/1':
            raise Invalid('PREVIEW_THEME_PAIRING_REQUIRED', 'Every story requires an explicit native Light/Dark pair')
        try:
            checked = subprocess.run(['node', str(ROOT / 'tools/openpencil/verify-theme-pairs.mjs'),
                str(folder / (folder.name + '.fig')), str(preview_record), str(folder / 'stories.json'),
                str(root / 'tokens.json')], capture_output=True, text=True, timeout=90)
            pair_result = json.loads(checked.stdout)
        except (OSError, subprocess.TimeoutExpired, ValueError) as error:
            raise Invalid('PREVIEW_THEME_PAIRING_BLOCKED', str(error))
        if checked.returncode or pair_result.get('overall') != 'PASS_LIMITED':
            raise Invalid('PREVIEW_THEME_PAIRING_INVALID', pair_result.get('detail', checked.stderr[-500:]))
    missing = [name for name, binding in coverage.sources(component).items() if name != 'ux' and not binding]
    return {'status': status, 'missingBindings': missing,
            'coverage': result['overall'], 'questions': result['questions'], 'semanticContract': semantic,
            'previewThemePairing': pair_result}


def inspect(repo, library):
    root = library_root(repo, library)
    index_path = root / 'library.json'
    if index_path.is_symlink():
        raise Invalid('REFERENCE_SYMLINK', index_path)
    index = strict(index_path)
    inspector = Inspector(root, repo, allow_partial=True)
    inspector.schema(inspector.index_schema, index)
    refs = list(index['components'].values())
    folder_names = set()
    for ref in refs:
        match = INDEX_PATH.fullmatch(ref)
        if not match:
            raise Invalid('COMPONENT_INDEX_PATH_INVALID', ref)
        folder_names.add(match[1])
    directory = root / 'components'
    if directory.is_symlink():
        raise Invalid('UNEXPECTED_COMPONENT_ENTRY', directory)
    if directory.exists():
        inventory(directory, set(), folder_names)
    bindings = inspector.run()
    components = {}
    if not bindings['errors']:
        for ref in refs:
            try:
                components[ref] = component_layout(repo, library, root, ref)
            except (Invalid, ValueError, OSError, TypeError, KeyError, AttributeError) as error:
                inspector.problem(getattr(error, 'code', 'COMPONENT_LAYOUT_INVALID'), root / ref, error)
    overall = bindings['overall']
    if inspector.errors and overall == 'PASS_LIMITED':
        overall = 'FAIL'
    if overall == 'PASS_LIMITED' and any(row['status'] == 'draft' for row in components.values()):
        overall = 'DRAFT'
    return {'overall': overall, 'release': False, 'library': library,
            'scope': 'component-layout-1, structural bindings and authoring coverage',
            'componentCount': len(refs), 'components': components, 'errors': inspector.errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--library', required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    try:
        result = inspect(args.repo, args.library)
    except (Invalid, OSError, ValueError, TypeError, KeyError, etree.Error) as error:
        result = {'overall': 'BLOCKED', 'release': False,
                  'diagnostic': {'code': getattr(error, 'code', 'LIBRARY_LAYOUT_INVALID'), 'detail': str(error)}}
    try:
        emit(result, args.repo, args.output, args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return {'PASS_LIMITED': 0, 'DRAFT': 1, 'FAIL': 2, 'BLOCKED': 2}[result['overall']]


if __name__ == '__main__':
    raise SystemExit(main())
