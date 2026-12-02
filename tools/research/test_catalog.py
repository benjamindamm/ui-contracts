import importlib.util
import json
import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('catalog_under_test',HERE/'catalog.py')
catalog=importlib.util.module_from_spec(spec);spec.loader.exec_module(catalog)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.repo=Path(self.temp.name).resolve()
        (self.repo/'archives').mkdir()
        self.data={'format':'ui-contracts-archive-catalog/1','entries':[{'id':'old','kind':'historical','entry':'docs/old/README.md','paths':['docs/old'],'storage':'tracked-frozen'}],
                   'historicalContexts':[{'prefix':'docs/snapshot','originalPrefix':''}],
                   'legacySourcePrefixes':{'components/':'docs/frozen/'},'legacySourceContexts':['docs/old/']}
        self.write('docs/old/README.md','old');self.save()

    def write(self,name,text):
        p=self.repo/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text);return p

    def save(self):self.write('archives/catalog.json',json.dumps(self.data))

    def test_paths_verified_without_loading_contents(self):
        self.assertEqual(catalog.verify(self.repo)['overall'],'PASS_LIMITED')
        self.write('docs/old/evidence.zip','not a ZIP and never read by catalogue')
        self.assertEqual(catalog.verify(self.repo)['overall'],'PASS_LIMITED')

    def test_missing_entry_and_escaping_path_fail(self):
        self.data['entries'][0]['entry']='missing.md';self.save()
        self.assertEqual(catalog.verify(self.repo)['overall'],'FAIL')
        self.data['entries'][0]['paths']=['../other'];self.save()
        self.assertEqual(catalog.verify(self.repo)['overall'],'FAIL')

    def test_direct_and_frozen_legacy_navigation_remain_unverified(self):
        self.write('docs/old/source.md','citation');self.write('docs/frozen/button.css','old CSS')
        r=catalog.resolve(self.repo,'docs/old/source.md','../../components/button.css')
        self.assertEqual(r['path'],'docs/frozen/button.css');self.assertTrue(r['sourceHashCheckRequired'])
        self.assertEqual(r['scope'],'navigation-only')

    def test_snapshot_context_restores_logical_repository_root(self):
        self.write('docs/snapshot/README.md','snapshot');self.write('libraries/README.md','current explanation')
        r=catalog.resolve(self.repo,'docs/snapshot/README.md','libraries/README.md#test')
        self.assertEqual(r['path'],'libraries/README.md');self.assertEqual(r['fragment'],'test')
        self.assertEqual(r['method'],'historical-context');self.assertTrue(r['sourceHashCheckRequired'])

    def test_current_documents_do_not_inherit_a_default_example_source(self):
        self.write('current/README.md','current request');self.write('docs/frozen/button.css','legacy CSS')
        with self.assertRaisesRegex(ValueError,'Unresolved'):
            catalog.resolve(self.repo,'current/README.md','../components/button.css')

    def test_unknown_locator_blocks_instead_of_guessing(self):
        with self.assertRaisesRegex(ValueError,'Unresolved'):
            catalog.resolve(self.repo,'docs/old/README.md','missing.md')
        with self.assertRaises(ValueError):catalog.resolve(self.repo,'docs/old/README.md','../../../../outside')

    def test_duplicate_ids_are_not_accepted(self):
        self.data['entries'].append(self.data['entries'][0]);self.save()
        with self.assertRaisesRegex(ValueError,'Duplicate'):catalog.read(self.repo)

    def test_resolver_does_not_modify_snapshot(self):
        p=self.write('docs/snapshot/README.md','immutable');self.write('libraries/README.md','current')
        before=p.read_bytes();catalog.resolve(self.repo,'docs/snapshot/README.md','libraries/README.md')
        self.assertEqual(p.read_bytes(),before)

    def policy(self):
        p=self.write('retained.txt','same bytes')
        value={'format':'ui-contracts-retention/1','retired':[{'path':'docs/old/removed.txt','replacement':'retained.txt','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'decision':'single-retained-copy'}],'keptSummaries':[]}
        self.write('archives/retention.json',json.dumps(value));self.data['retentionManifest']='archives/retention.json';self.save()
        return value

    def test_retired_duplicate_is_located_by_exact_hash(self):
        self.policy()
        r=catalog.resolve(self.repo,'docs/old/README.md','removed.txt')
        self.assertEqual(r['path'],'retained.txt');self.assertEqual(r['method'],'retained-identical-copy')
        self.assertEqual(catalog.verify(self.repo)['overall'],'PASS_LIMITED')

    def test_changed_replacement_is_not_an_equivalent_source(self):
        self.policy();self.write('retained.txt','different')
        self.assertEqual(catalog.verify(self.repo)['overall'],'FAIL')
        with self.assertRaisesRegex(ValueError,'missing or changed'):catalog.resolve(self.repo,'docs/old/README.md','removed.txt')

    def test_discarded_payload_is_not_replaced_by_a_summary_as_if_identical(self):
        data=self.policy();data['retired'][0]['replacement']=None
        self.write('archives/retention.json',json.dumps(data))
        with self.assertRaisesRegex(ValueError,'summary only'):catalog.resolve(self.repo,'docs/old/README.md','removed.txt')

    def test_actual_catalog_and_unknown_cli_id(self):
        self.assertEqual(catalog.verify(HERE.parents[1])['overall'],'PASS_LIMITED')
        r=subprocess.run(['python3',str(HERE/'catalog.py'),'--repo',str(self.repo),'show','unknown'],capture_output=True,text=True)
        self.assertEqual(r.returncode,2);self.assertEqual(json.loads(r.stdout)['overall'],'BLOCKED')


if __name__=='__main__':unittest.main()
