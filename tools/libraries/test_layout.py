"""Regression cases for the component folder convention and promotion gate."""
import json
import shutil
import sys
import tempfile
import unittest
import base64
from zipfile import ZipFile
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.libraries import check_layout, manage


class ComponentLayoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        fixture = ROOT / 'tools/completeness/examples'
        library = self.repo / 'libraries/demo'
        library.mkdir(parents=True)
        self.component = library / 'components/choice'
        self.validation = self.component / 'validation'
        self.record = self.validation / 'completeness.json'
        shutil.copytree(fixture / 'libraries/demo/components/choice', self.component)
        shutil.copy2(fixture / 'libraries/demo/library.json', library)
        shutil.copy2(fixture / 'libraries/demo/tokens.json', library)
        shutil.copytree(ROOT / 'tools/validation/schemas', self.repo / 'tools/validation/schemas')
        self.validation.mkdir()
        self.definition = json.loads((self.component / 'component.json').read_text())
        self.mapped = json.loads((fixture / 'mapped.json').read_text())
        self.write_component_and_record()

    def write_component_and_record(self, mapped=False):
        path = self.component / 'component.json'
        path.write_text(json.dumps(self.definition))
        record = check_layout.coverage.init_record(path, 'interactive-control/1')
        if mapped:
            record['requirements'] = self.mapped['requirements']
        self.record.write_text(json.dumps(record))

    def inspect(self):
        return check_layout.inspect(self.repo, 'demo')

    def assert_error(self, code):
        result = self.inspect()
        self.assertEqual(result['overall'], 'FAIL')
        self.assertIn(code, {row['code'] for row in result['errors']})

    def test_partial_draft_passes_layout_and_keeps_open_criteria(self):
        del self.definition['domains']['behavior']
        (self.component / 'behavior.scxml').unlink()
        self.write_component_and_record()
        result = self.inspect()
        self.assertEqual(result['overall'], 'DRAFT')
        row = result['components']['components/choice/component.json']
        self.assertEqual(row['coverage'], 'DRAFT_INCOMPLETE')
        self.assertFalse(result['release'])

    def test_partial_draft_checks_present_sources(self):
        del self.definition['domains']['behavior']
        (self.component / 'behavior.scxml').unlink()
        (self.component / 'interface.json').write_text('{}')
        self.write_component_and_record()
        result = self.inspect()
        self.assertEqual(result['overall'], 'BLOCKED')
        self.assertEqual(result['errors'][0]['code'], 'CEM_VERSION_UNSUPPORTED')

    def test_arbitrary_file_is_rejected(self):
        (self.component / 'render.mjs').touch()
        self.assert_error('UNEXPECTED_COMPONENT_ENTRY')

    def test_noncanonical_binding_is_rejected(self):
        (self.component / 'interface.json').rename(self.component / 'custom.json')
        self.definition['domains']['interface'] = './custom.json'
        self.write_component_and_record()
        self.assert_error('UNEXPECTED_COMPONENT_ENTRY')

    def test_same_file_with_noncanonical_path_is_rejected(self):
        self.definition['domains']['interface'] = './interface.json'
        self.write_component_and_record()
        self.assert_error('COMPONENT_SOURCE_NAME_INVALID')

    def test_unbound_contract_file_is_rejected(self):
        del self.definition['domains']['behavior']
        self.write_component_and_record()
        self.assert_error('COMPONENT_SOURCE_UNBOUND')

    def test_incomplete_coverage_cannot_be_marked_complete(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record()
        self.assert_error('INCOMPLETE_COMPONENT_MUST_BE_DRAFT')

    def test_complete_with_fresh_coverage_passes(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.add_preview()
        # Native FIG behavior is exercised independently in test_theme_pairs.mjs.
        with patch.object(check_layout.subprocess, 'run', return_value=SimpleNamespace(returncode=0,stdout='{"overall":"PASS_LIMITED"}',stderr='')) as verifier:
            self.assertEqual(self.inspect()['overall'], 'PASS_LIMITED')
            self.assertIn('verify-theme-pairs.mjs', verifier.call_args.args[0][1])

    def add_preview(self):
        (self.component / 'preview.png').write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aR1sAAAAASUVORK5CYII='))
        with ZipFile(self.component / 'choice.fig', 'w') as archive:
            archive.writestr('test-fixture', 'Only the existing ZIP format gate is exercised here')
        outputs = {name: check_layout.digest(self.component / name) for name in ['choice.fig', 'preview.png']}
        (self.validation / 'preview-check.json').write_text(json.dumps({'outputs': outputs,'themePairing':{'format':'light-dark-pairs/1'}}))

    def test_complete_without_native_pairing_is_rejected(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.add_preview()
        p = self.validation / 'preview-check.json'
        record = json.loads(p.read_text());record['themePairing'] = None
        p.write_text(json.dumps(record))
        self.assert_error('PREVIEW_THEME_PAIRING_REQUIRED')

    def test_complete_with_failed_native_pairing_is_rejected(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.add_preview()
        with patch.object(check_layout.subprocess, 'run', return_value=SimpleNamespace(returncode=2,stdout='{"overall":"FAIL","detail":"missing native dark state"}',stderr='')):
            self.assert_error('PREVIEW_THEME_PAIRING_INVALID')

    def test_native_verifier_unavailable_blocks_complete(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.add_preview()
        with patch.object(check_layout.subprocess, 'run', side_effect=OSError('node unavailable')):
            self.assert_error('PREVIEW_THEME_PAIRING_BLOCKED')

    def test_complete_without_preview_is_rejected_even_with_full_coverage(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.assert_error('COMPLETE_PREVIEW_REQUIRED')

    def test_empty_preview_is_rejected_even_with_matching_hashes(self):
        self.definition['status'] = 'complete'
        self.write_component_and_record(mapped=True)
        self.add_preview()
        (self.component / 'preview.png').write_bytes(b'')
        path = self.validation / 'preview-check.json'
        receipt = json.loads(path.read_text())
        receipt['outputs']['preview.png'] = check_layout.digest(self.component / 'preview.png')
        path.write_text(json.dumps(receipt))
        self.assert_error('PREVIEW_FILE_FORMAT_INVALID')

    def test_figma_observations_belong_in_figma_folder(self):
        figma = self.component / 'figma'
        figma.mkdir()
        observations = figma / 'figma-observations.json'
        observations.write_text('{}')
        self.assertEqual(self.inspect()['overall'], 'DRAFT')
        observations.rename(self.validation / observations.name)
        self.assert_error('UNEXPECTED_COMPONENT_ENTRY')

    def test_work_directory_is_local_and_excluded_from_the_manifest(self):
        before = manage.manifest(self.repo, 'demo')
        work = self.component / 'work'
        work.mkdir()
        (work / 'sketch.fig').write_bytes(b'local notes')
        (work / 'local-link').symlink_to(work / 'sketch.fig')
        self.assertEqual(self.inspect()['overall'], 'DRAFT')
        self.assertEqual(manage.manifest(self.repo, 'demo'), before)

    def test_contract_cannot_reference_local_work(self):
        work = self.component / 'work'
        work.mkdir()
        shutil.copy2(self.component / 'interface.json', work)
        self.definition['domains']['interface'] = 'work/interface.json'
        self.write_component_and_record()
        self.assert_error('REFERENCE_TO_COMPONENT_WORK')

    def test_preview_must_include_both_files_and_receipt(self):
        (self.component / 'preview.png').touch()
        self.assert_error('PREVIEW_FILES_MISSING')

    def test_preview_hash_mismatch_is_rejected(self):
        (self.component / 'preview.png').touch()
        (self.component / 'choice.fig').touch()
        (self.validation / 'preview-check.json').write_text('{"outputs": {}}')
        self.assert_error('PREVIEW_HASH_MISMATCH')


if __name__ == '__main__':
    unittest.main()
