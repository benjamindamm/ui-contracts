"""Compare BrowserOS captures and freshly decoded Figma receipts per family.

Read-only for the library. Capture source pages with BrowserOS before invoking;
this tool never downloads pages or invents capture records. No runtime certificate.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from source_comparison import headings, imports, normalize, prose_claims

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / 'libraries/shadcn'


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--captures', required=True, type=Path)
    parser.add_argument('--figma-receipt', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(LIB):
        parser.error('Choose a new output outside libraries/shadcn')
    fig = read(args.figma_receipt)
    fig_rows = {r['slug']: r for r in fig['records']}
    api = read(LIB / 'sources/react-api-inventory.json')['families']
    records = []
    for relative in read(LIB / 'library.json')['components'].values():
        folder = (LIB / relative).parent
        slug = folder.name
        captured_path = args.captures / (slug+'.json')
        capture = read(captured_path)
        if capture.get('error'):
            raise ValueError(f'{slug}: capture failed: {capture["error"]}')
        text = capture['text']
        errors = []
        if slug == 'calendar':
            text += '\n'+read(args.captures / 'calendar-manual.json')['text']
        component = read(folder / 'component.json')
        cem = read(folder / 'interface.json')
        declarations = {d['name'] for m in cem['modules'] for d in m.get('declarations', [])}
        documented_imports = imports(text, slug)
        other_exports = []
        for name in documented_imports:
            if name in declarations:
                continue
            if name in api[slug].get('exports', []):
                other_exports.append({'name': name, 'classification': 'pinned-public-helper-or-type'})
            elif slug == 'data-table' and name == 'DataTable':
                other_exports.append({'name': name, 'classification': 'documentation-local-recipe; contract DataTableRecipe'})
            else:
                errors.append('Unaccounted documented import: '+name)
        source = LIB / 'sources/shadcn/apps/v4/content/docs/components/base' / (slug+'.mdx.source')
        doc = {'url': capture['url'], 'captureSha256': sha(captured_path), 'imports': documented_imports, 'otherExports': other_exports}
        if source.exists():
            frozen = source.read_text()
            frozen_headings = headings(frozen)
            current_headings = headings(capture['text'], website=True)
            doc.update({'frozenSource': str(source.relative_to(LIB)), 'frozenSourceSha256': sha(source), 'sectionCount': len(frozen_headings), 'sectionsMatch': set(frozen_headings) == set(current_headings)})
            if not doc['sectionsMatch']:
                errors.append('Documentation section drift')
            claims = prose_claims(frozen)
            normalized = normalize(text)
            missing = [claim for claim in claims if normalize(claim) not in normalized]
            doc.update({'proseClaimsCompared': len(claims), 'proseClaimsFound': len(claims)-len(missing), 'notVisibleProse': missing})
        else:
            kind = slug.removeprefix('chart-')
            expected_section = '## '+kind.capitalize()+' Charts'
            doc.update({'gallerySection': expected_section, 'gallerySectionPresent': expected_section in text, 'proseClaimsCompared': 0, 'proseClaimsFound': 0})
            if not doc['gallerySectionPresent']:
                errors.append('Expected chart gallery section missing')
            demo_path = args.captures / (slug+'-demo.json')
            demo = read(demo_path)
            doc['selectedDemo'] = {'url': demo['url'], 'captureSha256': sha(demo_path), 'scope': 'Demo page and caption read; no live dataset or all chart variants asserted'}
        f = fig_rows[slug]
        if f['issues'] or f['observationDifferences'] or any(m['comparable'] and not m['equal'] for m in f['measurements']):
            errors.append('Original Figma source mismatch')
        records.append({'slug': slug, 'componentId': component['id'], 'contractStatus': component['status'], 'componentSha256': sha(folder/'component.json'), 'domainHashes': {n: sha(folder/n) for n in ['interface.json','layout.css','behavior.scxml','accessibility.html','accessibility.rules.json']}, 'result': 'FAIL' if errors else 'PASS_LIMITED', 'errors': errors, 'website': doc, 'figma': {'pageId': f['pageId'], 'sourceHashMatches': f['sourceHashMatches'], 'mastersInventoried': f['actualMasterCount'], 'observationFieldsCompared': f['observationFieldsCompared'], 'observationDifferences': f['observationDifferences'], 'specimenReferencesCompared': len(f['specimensChecked']), 'measurementsCompared': sum(m['comparable'] for m in f['measurements']), 'policyOrUnstructuredMeasurements': sum(not m['comparable'] for m in f['measurements']), 'selectedSpecimenCoverageIsNotEveryVariant': bool(f['mastersWithoutSpecimen']), 'issues': f['issues']}})
    result = {'format': 'shadcn-per-component-source-comparison/1', 'checkedAt': datetime.now(timezone.utc).isoformat(), 'result': 'FAIL' if any(r['errors'] for r in records) else 'PASS_LIMITED', 'release': False, 'figmaSource': {'path': fig['source'], 'sha256': fig['sha256'], 'receiptSha256': sha(args.figma_receipt)}, 'records': records, 'counts': {'families': len(records), 'passedLimited': sum(r['result']=='PASS_LIMITED' for r in records), 'failed': sum(r['result']=='FAIL' for r in records), 'figmaMasters': sum(r['figma']['mastersInventoried'] for r in records), 'figmaObservationFields': sum(r['figma']['observationFieldsCompared'] for r in records), 'figmaSpecimenReferences': sum(r['figma']['specimenReferencesCompared'] for r in records), 'figmaMeasurements': sum(r['figma']['measurementsCompared'] for r in records), 'proseClaimsCompared': sum(r['website']['proseClaimsCompared'] for r in records), 'proseClaimsFound': sum(r['website']['proseClaimsFound'] for r in records)}, 'limits': ['Original local Figma export, not latest cloud revision.', 'Website source-document correspondence and public composition; not every interactive demo or CSS pixel.', 'Stored observations redecoded, not a new native render comparison.', 'Opaque inherited prop types and declared adaptations are not a guarantee that every documented combination is implemented.', 'No live dataset equality, live assistive-technology or general runtime conformance asserted.']}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    print(json.dumps({'result': result['result'], **result['counts']}))
    return 1 if result['result'] == 'FAIL' else 0


if __name__ == '__main__':
    raise SystemExit(main())
