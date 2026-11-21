#!/usr/bin/env python3
"""Export a portable, read-only contract library; never overwrite an export."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from manage import ROOT, library_root

FORMAT = 'ui-contracts-export/v1'
TEXT = {'.md', '.json', '.css', '.html', '.scxml', '.xml', '.txt', '.svg', '.yaml', '.yml', '.js', '.mjs', '.ts'}
# Explicit local paths, including repository-root provenance embedded in prose/JSON keys.
PATHS = re.compile(r'(?<![\w:/])(?:(?:\.\./)+|\./|(?:libraries|tools|apps|docs|skills|schemas|\.figma-pool)/|/(?:Users|home|tmp|private|var)/)[^\s`\"\'<>()[\]{},;]+')
ABSOLUTE = re.compile(r'file://[^\s`\"\'<>()[\]{},;]+|(?<![A-Za-z])[A-Za-z]:[\\/][^\s`\"\'<>()[\]{},;]+|(?<=[`\"\'(])/[^\s`\"\'<>()[\]{},;]+')
LINKS = re.compile(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def revision(files):
    return digest(json.dumps(sorted(files.items()), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def files_under(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Expected a directory without symlinks: ' + str(root))
    result = []
    for folder, dirs, names in os.walk(root, followlinks=False):
        for name in dirs + names:
            p = Path(folder) / name
            if p.is_symlink():
                raise ValueError('Symlinks are not exportable: ' + str(p))
            if p.is_file():
                result.append(p)
            elif not p.is_dir():
                raise ValueError('Only regular files and directories are exportable: ' + str(p))
    return sorted(result)


def portable_text(text, source, root, repo, records, origin=None):
    if origin is not None and source.suffix == '.md':
        # A relocated immutable snapshot needs an explicit original link base.
        # Only export-copy links change; source bytes and their hashes remain.
        def archived_link(match):
            raw = match.group(1)
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc or raw.startswith('#'):
                return match.group(0)
            target = (origin.parent / unquote(parsed.path)).resolve()
            if target.is_relative_to(root):
                if not target.exists():
                    raise ValueError('Unresolved archived link: ' + raw)
                replacement = urlunsplit(('', '', quote(os.path.relpath(target, source.parent), safe='/.'), parsed.query, parsed.fragment))
            else:
                identity = target.relative_to(repo).as_posix() if target.is_relative_to(repo) else str(target)
                replacement = 'provenance://source/' + quote(identity, safe='')
                records.setdefault(replacement, {'kind': 'historical-source-identifier', 'available': False})
            # The label may itself contain the same path. Replace the captured
            # destination only; rewriting the first matching text corrupts links.
            start = match.start(1) - match.start(0)
            value = match.group(0)
            return value[:start] + replacement + value[start + len(raw):]
        text = LINKS.sub(archived_link, text)
    def replace(match):
        raw = match.group(0)
        path = raw.split('#', 1)[0]
        if path.startswith(('libraries/', 'tools/', 'apps/', 'docs/', 'skills/', 'schemas/', '.figma-pool/')):
            target = repo / path
            historical = True
        else:
            target = source.parent / path
            historical = False
        target = target.resolve()
        if target.is_relative_to(root) and not historical:
            return raw
        # This URI is an identifier only. It cannot resolve to a local file.
        identity = target.relative_to(repo).as_posix() if target.is_relative_to(repo) else path
        uri = 'provenance://source/' + quote(identity, safe='')
        records.setdefault(uri, {'kind': 'historical-source-identifier', 'available': False})
        return uri
    def absolute(match):
        uri = 'provenance://source/' + quote(match.group(0), safe='')
        records.setdefault(uri, {'kind': 'historical-source-identifier', 'available': False})
        return uri
    return PATHS.sub(replace, ABSOLUTE.sub(absolute, text))


def check_links(root):
    """Check local Markdown links and explicit local paths for package escape."""
    for p in files_under(root):
        if p.suffix not in TEXT:
            continue
        text = p.read_text(encoding='utf-8')
        if ABSOLUTE.search(text):
            raise ValueError('Absolute local reference in ' + str(p.relative_to(root)))
        for match in PATHS.finditer(text):
            raw = match.group(0)
            target = (p.parent / unquote(raw.split('#')[0])).resolve()
            if not target.is_relative_to(root.resolve()):
                raise ValueError('External local reference in ' + str(p.relative_to(root)))
        if p.suffix != '.md':
            continue
        for link in LINKS.findall(text):
            parsed = urlsplit(link)
            if parsed.scheme in ('http', 'https', 'mailto', 'provenance') or link.startswith('#'):
                continue
            if parsed.scheme or parsed.netloc:
                raise ValueError('Unsupported link: ' + link)
            target = (p.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                raise ValueError('Unresolved local link in ' + str(p.relative_to(root)) + ': ' + link)


def verify(root):
    root = Path(root).absolute()
    actual = files_under(root)
    manifest_path = root / 'manifest.json'
    data = json.loads(manifest_path.read_text(encoding='utf-8'))
    if data.get('format') != FORMAT or not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', data.get('library', '')):
        raise ValueError('Invalid export format or library')
    declared = data.get('files')
    if not isinstance(declared, dict):
        raise ValueError('Missing file map')
    for name, value in declared.items():
        parts = PurePosixPath(name)
        if parts.is_absolute() or '..' in parts.parts or '\\' in name or str(parts) != name or not re.fullmatch('[a-f0-9]{64}', value):
            raise ValueError('Unsafe manifest entry: ' + name)
    observed = {p.relative_to(root).as_posix(): digest(p.read_bytes()) for p in actual if p != manifest_path}
    if observed != declared or data.get('revision') != revision(observed):
        raise ValueError('Export hashes or revision do not match')
    for required in ('library/library.json', 'dependencies.json', 'provenance.json', 'skills/ui-contracts/SKILL.md'):
        if required not in declared:
            raise ValueError('Missing required payload: ' + required)
    check_links(root)
    return data


def export(repo, name, out):
    repo = Path(repo).resolve()
    root = library_root(repo, name).resolve()
    source_files = files_under(root)
    contexts = {}
    context_path = root / 'validation/archive-contexts.json'
    if context_path.exists():
        context = json.loads(context_path.read_text())
        if context.get('format') != 'ui-contracts-archive-contexts/1':
            raise ValueError('Invalid archive context format')
        for archived, row in context.get('files', {}).items():
            for path in (archived, row['origin']):
                if PurePosixPath(path).is_absolute() or '..' in PurePosixPath(path).parts or '\\' in path:
                    raise ValueError('Unsafe archive context path')
            source = root / archived
            origin = root / row['origin']
            if not source.is_file() or not origin.is_file() or digest(source.read_bytes()) != row['sha256']:
                raise ValueError('Archive context source drift')
            contexts[archived] = origin
    out = Path(out).absolute()
    # Reject symlink ancestors even if they point to an otherwise permissible location.
    if any(p.is_symlink() for p in [out, *out.parents]):
        raise ValueError('Output paths must not use symlinks')
    out = out.resolve()
    if out.is_relative_to(repo / 'libraries') or out == repo:
        raise ValueError('Output must not modify library sources')
    if out.exists():
        raise ValueError('Output already exists; choose a new directory')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir()  # Exclusive reservation; never merge revisions.
    try:
        records = {}
        source_hashes = {}
        changed = []
        for folder, dirs, names in os.walk(root):
            (out / 'library' / Path(folder).relative_to(root)).mkdir(parents=True, exist_ok=True)
        for source in source_files:
            rel = source.relative_to(root)
            data = source.read_bytes()
            source_hashes['library/' + rel.as_posix()] = digest(data)
            dest = out / 'library' / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if source.suffix in TEXT:
                data = portable_text(data.decode('utf-8'), source, root, repo, records, contexts.get(rel.as_posix())).encode('utf-8')
                if digest(data) != source_hashes['library/' + rel.as_posix()]:
                    changed.append('library/' + rel.as_posix())
            dest.write_bytes(data)
        skill = out / 'skills/ui-contracts'
        (skill / 'references').mkdir(parents=True)
        (skill / 'SKILL.md').write_text('''---
name: ui-contracts
description: Read the bundled contract library and assess component suitability with explicit draft and evidence limits. No authoring or validation runtime is included.
---

# Portable contract reading

Use only the explicitly selected library named in [the manifest](../../manifest.json).
The package root is two directories above this skill, independent of its install location.
Begin with [the library index](../../library/library.json), then follow only relevant component bindings.
For component choice and UX assessment, load [reading guidance](references/reading.md).
Do not claim authoring helpers, schema checks, policy evaluation, or browser tests are installed.
This package is a read-only source snapshot; drafts and missing evidence remain drafts.
''', encoding='utf-8')
        (skill / 'references/reading.md').write_text('''# Read contracts and assess UX suitability

1. Read the selected component definition and its bound sources. Keep CEM interface, DTCG/CSS visual rules, SCXML behavior, and HTML/ARIA accessibility distinct. Preserve identifiers, states, types and units across these boundaries.
2. Establish the user task, input/output value contract, context and accessibility needs. Unknown facts are unknown, not false. Ask when a missing fact changes the choice.
3. Follow optional UX and selection bindings only when present. Compare declared capabilities with the task. Separate source-backed rules, derived judgments, assumptions and observations. Do not invent a selection policy or import another library's defaults.
4. Missing domains, contradictory claims and open coverage criteria prevent claims of completeness. Historical receipts describe their original sources, not this export or a browser implementation. Manifest hashes establish file integrity only.
5. State the library and export revision, component IDs, actual evidence, limitations and target checks still required. Never equate draft coverage, static previews or historical passes with general accessibility, usable UX or runtime acceptance.
6. Reading this package requires only text/JSON/XML/CSS readers. No source repository is needed. Authoring, executable validation and rendering require a separately supplied toolchain; none is bundled or promised here.
''', encoding='utf-8')
        (out / 'README.md').write_text(f'''# Portable UI Contracts: {name}

Start at [the library index](library/library.json) and [the reading skill](skills/ui-contracts/SKILL.md).
Copy this entire directory to use it independently. Relative paths are package-local.
The skill is designed for use in this package; do not move its folder without the package.

[The manifest](manifest.json) hashes every payload file (it excludes itself).
Revision is SHA-256 of the compact UTF-8 JSON array of sorted [path, sha256] pairs.
This establishes snapshot integrity, not contract or browser acceptance.

[Provenance](provenance.json) preserves original source hashes and lists transformed files.
Export copies replace repository-local historical references with non-resolving provenance URIs.
These URIs are historical identifiers, not links or executable commands. Text may describe
original export commands; those tools are not included and cannot be run from this package.
Historical receipts retain original hashes: they are not current verification receipts after
reference rewriting. The original library is never changed. Binary assets are copied byte-for-byte.
[Dependencies](dependencies.json) distinguishes included data from external provenance and tools.
''', encoding='utf-8')
        write_json(out / 'provenance.json', {'kind': 'historical-provenance', 'sourceLibrary': name,
                   'originalFiles': source_hashes, 'rewrittenFiles': changed, 'identifiers': records,
                   'receiptScope': 'Original source hashes only; not verification of rewritten export files.'})
        urls = sorted(set(url for p in source_files if p.suffix in TEXT for url in re.findall(r'https?://[^\s<>"\')]+', p.read_text(encoding='utf-8'))))
        write_json(out / 'dependencies.json', {'kind': 'portable-library-dependencies',
                   'reading': {'localSourceRepositoryRequired': False, 'requires': ['UTF-8 text, JSON, CSS and XML reader'], 'included': ['contract library', 'binary assets', 'read-only skill']},
                   'externalProvenance': {'urls': urls, 'localIdentifiers': sorted(records), 'resolution': 'Historical only; original external local files are not included.'},
                   'optionalTools': {'included': False, 'purposes': ['authoring', 'schema and semantic validation', 'Figma/OpenPencil rendering', 'browser acceptance'], 'requirements': 'Obtain the matching toolchain and its own dependencies separately. No execution or compatibility claim.'}})
        payload = {p.relative_to(out).as_posix(): digest(p.read_bytes()) for p in files_under(out)}
        write_json(out / 'manifest.json', {'format': FORMAT, 'library': name, 'revision': revision(payload), 'files': dict(sorted(payload.items()))})
        return verify(out)
    except Exception:
        shutil.rmtree(out)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--library')
    parser.add_argument('--out', type=Path)
    parser.add_argument('--verify', type=Path)
    args = parser.parse_args()
    try:
        if args.verify:
            if args.library or args.out:
                raise ValueError('--verify cannot be combined with --library/--out')
            result = verify(args.verify)
        elif args.library and args.out:
            result = export(args.repo, args.library, args.out)
        else:
            raise ValueError('Provide --library ID --out NEW_DIRECTORY or --verify DIRECTORY')
        print(json.dumps({'overall': 'PASS_LIMITED', 'scope': 'portable-package-integrity', 'release': False, 'library': result['library'], 'revision': result['revision'], 'files': len(result['files'])}))
        return 0
    except (OSError, ValueError, TypeError, UnicodeError) as exc:
        print(json.dumps({'overall': 'BLOCKED', 'release': False, 'diagnostic': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
