import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import hashlib

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('archive_policy', HERE / 'evidence_policy.py')
policy = importlib.util.module_from_spec(spec); spec.loader.exec_module(policy)


class EvidencePolicyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name).resolve()
        self.git('init', '-q')
        shutil.copy2(HERE.parents[1] / '.gitignore', self.repo / '.gitignore')

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.PIPE)

    def write(self, path, content=b'archive'):
        target = self.repo / path; target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(content)
        return target

    def test_ignored_everywhere_and_case_insensitive(self):
        for path in ['archives/shadcn/evidence.zip','docs/research/runs/x/evidence.zip',
                     'tmp/EXTRA-EVIDENCE.ZIP','work/evidence/archive.ZIP','work/my-EvIdEnCe-bundle/part.zip']:
            with self.subTest(path=path):
                self.write(path); self.git('check-ignore', path)
        self.assertFalse(policy.prohibited('icons.zip'))
        self.assertFalse(policy.prohibited('evidence.json'))

    def test_force_added_evidence_cannot_pass_check(self):
        self.write('archives/test/evidence.zip'); self.git('add','-f','archives/test/evidence.zip')
        self.assertEqual(policy.check(self.repo)['trackedEvidenceZips'], ['archives/test/evidence.zip'])
        self.git('rm','--cached','archives/test/evidence.zip')
        self.assertEqual(policy.check(self.repo)['overall'],'PASS')
        self.assertTrue((self.repo/'archives/test/evidence.zip').exists())

    def legacy(self):
        path='archives/test/evidence.zip'; data=b'original evidence bytes\x00'
        self.external=self.repo/'external-cache'
        source=self.external/path;source.parent.mkdir(parents=True);source.write_bytes(data)
        self.write('archives/local-evidence.json',json.dumps({'format':'ui-contracts-local-evidence/1','sourceRevision':'a'*40,
             'archives':{path:{'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}}}).encode())
        return path,data

    def test_explicit_restore_is_hash_checked_local_and_still_ignored(self):
        path,data=self.legacy()
        self.assertEqual(policy.restore(self.repo,path,self.external)['overall'],'RESTORED')
        self.assertEqual((self.repo/path).read_bytes(),data)
        self.assertEqual(policy.restore(self.repo,path)['overall'],'VERIFIED_LOCAL')
        self.assertEqual(policy.check(self.repo)['overall'],'PASS');self.git('check-ignore',path)

    def test_restore_never_overwrites_drift(self):
        path,_=self.legacy();self.write(path,b'changed')
        with self.assertRaisesRegex(ValueError,'hash mismatch'):policy.restore(self.repo,path,self.external)
        self.assertEqual((self.repo/path).read_bytes(),b'changed')

    def test_missing_external_archive_never_uses_history_or_network(self):
        path,_=self.legacy()
        with self.assertRaisesRegex(ValueError,'External archive required'):policy.restore(self.repo,path)
        self.assertFalse((self.repo/path).exists())
        source=self.external/path;source.write_bytes(b'corrupt')
        with self.assertRaisesRegex(ValueError,'hash mismatch'):policy.restore(self.repo,path,self.external)
        self.assertFalse((self.repo/path).exists())

    def test_unknown_path_or_symlink_is_rejected(self):
        path,_=self.legacy()
        with self.assertRaises(ValueError):policy.restore(self.repo,'../evidence.zip')
        (self.repo/path).parent.mkdir(parents=True,exist_ok=True)
        (self.repo/path).symlink_to(self.repo/'other')
        with self.assertRaisesRegex(ValueError,'Symlink'):policy.restore(self.repo,path)


if __name__=='__main__':unittest.main()
