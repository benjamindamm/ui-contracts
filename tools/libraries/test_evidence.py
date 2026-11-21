import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('evidence', Path(__file__).with_name('evidence.py'))
evidence = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evidence)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name).resolve()
        self.root = self.repo / 'libraries/shadcn'
        self.paths = ['sources/upstream/LICENSE', 'validation/history/run/a.json', 'components/button/validation/history/old/result.json']
        for p in self.paths + ['sources/manifest.json', 'components/button/component.json']:
            target = self.root / p
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b'original\x00\xff\n')

    def test_deterministic_and_lossless_restore(self):
        first = evidence.pack(self.repo, 'shadcn')
        self.assertEqual(first['files'], 3)
        self.assertEqual(first, evidence.pack(self.repo, 'shadcn'))
        for p in self.paths:
            (self.root / p).unlink()
        self.assertEqual(evidence.restore(self.repo, 'shadcn')['restored'], 3)
        for p in self.paths:
            self.assertEqual((self.root / p).read_bytes(), b'original\x00\xff\n')
        self.assertEqual(evidence.restore(self.repo, 'shadcn')['restored'], 0)

    def test_drift_is_never_overwritten(self):
        evidence.pack(self.repo, 'shadcn')
        (self.root / self.paths[0]).write_text('changed')
        with self.assertRaises(ValueError):
            evidence.restore(self.repo, 'shadcn')
        self.assertEqual((self.root / self.paths[0]).read_text(), 'changed')

    def test_corruption_rejected(self):
        evidence.pack(self.repo, 'shadcn')
        with (self.repo / 'archives/shadcn/evidence.zip').open('ab') as f:
            f.write(b'corrupt')
        with self.assertRaises(ValueError):
            evidence.restore(self.repo, 'shadcn')

    def test_unsafe_path_rejected(self):
        for p in ['../bad', '/absolute', 'sources/../../bad', 'tokens.css', 'sources/upstream/../bad']:
            with self.assertRaises(ValueError):
                evidence.safe_target(self.root, p)
        (self.root / 'sources/link').symlink_to(self.repo, target_is_directory=True)
        with self.assertRaises(ValueError):
            evidence.safe_target(self.root, 'sources/link/bad')
