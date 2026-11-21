#!/usr/bin/env python3
"""Portable export regression: no repo dependency, source mutation or escaping paths."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from export import ROOT, export, files_under, revision, verify


class PortableExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name).resolve()
        self.repo = self.base / 'repo'
        self.library = self.repo / 'libraries/demo'
        self.library.mkdir(parents=True)
        (self.library / 'library.json').write_text('{"components": {}}')
        (self.library / 'tokens.json').write_text('{}')
        (self.library / 'README.md').write_text('[tokens](tokens.json) [historical](../../tools/old.py)')
        (self.library / 'asset.bin').write_bytes(bytes(range(256)))
        self.out = self.base / 'export'

    def tearDown(self):
        self.temp.cleanup()

    def snapshot(self, root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in files_under(root)}

    def test_portable_copy_after_source_removed(self):
        before = self.snapshot(self.repo)
        result = export(self.repo, 'demo', self.out)
        self.assertEqual(before, self.snapshot(self.repo))
        self.assertEqual(bytes(range(256)), (self.out / 'library/asset.bin').read_bytes())
        self.assertIn('provenance://source/tools%2Fold.py', (self.out / 'library/README.md').read_text())
        independent = self.base / 'elsewhere/copied'
        shutil.copytree(self.out, independent)
        shutil.rmtree(self.repo)
        shutil.rmtree(self.out)
        self.assertEqual(result, verify(independent))
        pairs = sorted(result['files'].items())
        expected = hashlib.sha256(json.dumps(pairs, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()
        self.assertEqual(expected, result['revision'])

    def test_reproducible_and_exclusive(self):
        first = export(self.repo, 'demo', self.out)
        second = export(self.repo, 'demo', self.base / 'second')
        self.assertEqual(first, second)
        with self.assertRaises(ValueError):
            export(self.repo, 'demo', self.out)
        self.assertEqual(first, verify(self.out))

    def test_tampering_extra_files_and_bad_revision(self):
        export(self.repo, 'demo', self.out)
        token = self.out / 'library/tokens.json'
        token.write_text('{"changed":true}')
        with self.assertRaises(ValueError): verify(self.out)
        token.write_text('{}')
        extra = self.out / 'extra'
        extra.write_text('untracked')
        with self.assertRaises(ValueError): verify(self.out)
        extra.unlink()
        path = self.out / 'manifest.json'
        data = json.loads(path.read_text()); data['revision'] = '0' * 64
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError): verify(self.out)

    def test_symlinks_and_traversal_rejected(self):
        (self.library / 'alias').symlink_to(self.library / 'tokens.json')
        with self.assertRaises(ValueError): export(self.repo, 'demo', self.out)
        self.assertFalse(self.out.exists())
        (self.library / 'alias').unlink()
        export(self.repo, 'demo', self.out)
        (self.out / 'linked').symlink_to(self.library)
        with self.assertRaises(ValueError): verify(self.out)
        (self.out / 'linked').unlink()
        manifest = self.out / 'manifest.json'
        data = json.loads(manifest.read_text()); data['files']['../escape'] = '0' * 64
        manifest.write_text(json.dumps(data))
        with self.assertRaises(ValueError): verify(self.out)
        with self.assertRaises(ValueError): export(self.repo, '../demo', self.base / 'bad')
        with self.assertRaises(ValueError): export(self.repo, 'demo', self.library / 'nested')

    def test_absolute_provenance_and_symlink_roots(self):
        refs = 'file:///etc/source.json C:\\sources\\old.json [absolute](/etc/source.json) url(/etc/style.css)'
        (self.library / 'README.md').write_text(refs)
        export(self.repo, 'demo', self.out)
        text = (self.out / 'library/README.md').read_text()
        self.assertEqual(4, text.count('provenance://source/'))
        self.assertNotIn('file://', text)
        alias = self.base / 'alias'
        alias.symlink_to(self.out, target_is_directory=True)
        with self.assertRaises(ValueError): verify(alias)
        shutil.rmtree(self.out)
        shutil.rmtree(self.library)
        self.library.symlink_to(alias, target_is_directory=True)
        with self.assertRaises(ValueError): export(self.repo, 'demo', self.out)

    def test_unresolved_local_markdown_links_rollback(self):
        (self.library / 'README.md').write_text('[missing](missing.json)')
        with self.assertRaises(ValueError): export(self.repo, 'demo', self.out)
        self.assertFalse(self.out.exists())

    def test_explicit_archived_markdown_context_preserves_original_bytes(self):
        component=self.library/'components/card';component.mkdir(parents=True)
        (component/'README.md').write_text('[tokens](../../tokens.json)')
        archive=self.library/'validation/history/import/card';archive.mkdir(parents=True)
        text='[tokens](../../tokens.json) [outside](../../../../apps/lab/README.md)'
        (archive/'README.md').write_text(text)
        contexts={'format':'ui-contracts-archive-contexts/1','files':{'validation/history/import/card/README.md':{'origin':'components/card/README.md','sha256':hashlib.sha256(text.encode()).hexdigest()}}}
        (self.library/'validation/archive-contexts.json').write_text(json.dumps(contexts))
        before=self.snapshot(self.library)
        export(self.repo,'demo',self.out)
        self.assertEqual(before,self.snapshot(self.library))
        copied=(self.out/'library/validation/history/import/card/README.md').read_text()
        self.assertIn('../../../../tokens.json',copied)
        self.assertIn('provenance://source/apps%2Flab%2FREADME.md',copied)
        verify(self.out)
        shutil.rmtree(self.out)
        (archive/'README.md').write_text(text+' drift')
        with self.assertRaisesRegex(ValueError,'context source drift'):
            export(self.repo,'demo',self.out)

    def test_hash_valid_but_escaping_link_rejected(self):
        export(self.repo, 'demo', self.out)
        readme = self.out / 'library/README.md'
        readme.write_text('[outside](../../outside)')
        manifest = self.out / 'manifest.json'
        data = json.loads(manifest.read_text())
        data['files']['library/README.md'] = hashlib.sha256(readme.read_bytes()).hexdigest()
        data['revision'] = revision(data['files'])
        manifest.write_text(json.dumps(data))
        with self.assertRaises(ValueError): verify(self.out)

    def test_archive_link_label_equal_to_destination_is_preserved(self):
        archive = self.library / 'validation/history/before'
        archive.mkdir(parents=True)
        text = '[tokens.json](tokens.json#color) [tokens.json](tokens.json)'
        (archive / 'README.md').write_text(text)
        contexts = {'format': 'ui-contracts-archive-contexts/1', 'files': {
            'validation/history/before/README.md': {
                'origin': 'README.md', 'sha256': hashlib.sha256(text.encode()).hexdigest()
            }
        }}
        (self.library / 'validation/archive-contexts.json').write_text(json.dumps(contexts))
        export(self.repo, 'demo', self.out)
        self.assertEqual(text, (archive / 'README.md').read_text())
        self.assertEqual('[tokens.json](../../../tokens.json#color) [tokens.json](../../../tokens.json)',
                         (self.out / 'library/validation/history/before/README.md').read_text())
        verify(self.out)

    def test_real_shadcn_complete_and_source_unchanged(self):
        source = ROOT / 'libraries/shadcn'
        before = self.snapshot(source)
        result = export(ROOT, 'shadcn', self.out)
        self.assertEqual(before, self.snapshot(source))
        self.assertEqual(set(before), {p.relative_to(self.out / 'library').as_posix() for p in files_under(self.out / 'library')})
        for rel, data in before.items():
            if rel.endswith(('.png', '.fig')):
                self.assertEqual(data, (self.out / 'library' / rel).read_bytes())
        self.assertEqual(result, verify(self.out))
        self.assertFalse(json.loads((self.out / 'dependencies.json').read_text())['reading']['localSourceRepositoryRequired'])


if __name__ == '__main__':
    unittest.main()
