import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('report_view_tests', Path(__file__).with_name('report_view.py'))
reader = importlib.util.module_from_spec(spec); spec.loader.exec_module(reader)

class ReportViewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'proof.json'
        self.data = {'overall':'FAIL','release':False,'targetValidationRequired':True,
                     'items':[{'a/b~c': {'value': None, 'actual': False}}], 'large':'x'*9000}
        self.path.write_text(json.dumps(self.data))
        self.sha = hashlib.sha256(self.path.read_bytes()).hexdigest()
    def test_exact_escaped_value_and_failure_status_preserved(self):
        before = self.path.read_bytes()
        value = json.loads(reader.view(self.path,self.sha,['/items/0/a~1b~0c']))
        self.assertEqual(value['values']['/items/0/a~1b~0c'],self.data['items'][0]['a/b~c'])
        self.assertEqual(value['sourceStatus']['overall'],'FAIL')
        self.assertTrue(value['sourceStatus']['targetValidationRequired'])
        self.assertEqual(before,self.path.read_bytes())
        self.assertNotIn('large',value['values'])
    def test_different_hash_blocks_readback(self):
        with self.assertRaisesRegex(ValueError,'SHA-256 mismatch'): reader.view(self.path,'0'*64,['/overall'])
    def test_missing_pointer_is_not_silently_dropped(self):
        with self.assertRaisesRegex(ValueError,'Missing pointer'): reader.view(self.path,self.sha,['/missing'])
    def test_overflow_is_not_truncated(self):
        with self.assertRaisesRegex(ValueError,'nothing truncated'): reader.view(self.path,self.sha,['/large'])
    def test_array_negative_and_leading_zero_indices_rejected(self):
        for pointer in ['/items/-1','/items/01','/items/2','/items/-']:
            with self.subTest(pointer=pointer), self.assertRaises(ValueError):reader.view(self.path,self.sha,[pointer])
    def test_invalid_escape_rejected(self):
        with self.assertRaisesRegex(ValueError,'escape'):reader.view(self.path,self.sha,['/a~2b'])
    def test_duplicate_keys_block(self):
        self.path.write_text('{"overall":"FAIL","overall":"PASS"}')
        sha=hashlib.sha256(self.path.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'Duplicate'):reader.view(self.path,sha,['/overall'])
    def test_invalid_numeric_constant_blocked(self):
        self.path.write_text('{"x":NaN}')
        sha=hashlib.sha256(self.path.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'Invalid JSON number'):reader.view(self.path,sha,['/x'])
if __name__=='__main__':unittest.main()
