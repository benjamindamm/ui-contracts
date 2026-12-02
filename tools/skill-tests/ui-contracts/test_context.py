import importlib.util,shutil,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('thin_context_guard',Path(__file__).with_name('context_guard.py'));guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
class ContextTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.repo=Path(self.tmp.name);self.skill=self.repo/'skills/ui-contracts';shutil.copytree(ROOT/'skills/ui-contracts',self.skill,ignore=shutil.ignore_patterns('__pycache__'))
  for n in ['AGENTS.md','CLAUDE.md','GEMINI.md']:shutil.copy2(ROOT/n,self.repo/n)
  # Targets of shared AGENTS links, without loading their file bodies into any model.
  for n in ['docs/README.md','libraries/README.md','docs/research/DOCUMENT-INDEX.md','docs/research/analyses/INITIAL-CONTEXT/ENTRYPOINTS.md','apps/AGENTS.md','archives/RETENTION.md']:
   p=self.repo/n;p.parent.mkdir(parents=True,exist_ok=True);p.touch()
  (self.repo/'libraries/README.md').write_text('## Komponentenordner\n')
 def test_current_compact_routes_pass(self):self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'PASS_LIMITED')
 def test_growing_core_is_detected(self):
  p=self.skill/'SKILL.md';p.write_text(p.read_text()+'\n'+'x'*3201);self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_missing_detail_route_is_detected(self):
  (self.skill/'references/integration-review.md').unlink();self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_eager_import_is_detected(self):
  p=self.skill/'SKILL.md';p.write_text(p.read_text()+'\n@references/workflow.md\n');self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_inflated_assigned_role_is_detected(self):
  p=self.skill/'references/roles/builder.md';p.write_text('x'*3501);self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_valid_fragment_is_not_treated_as_a_file(self):
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'PASS_LIMITED')
 def test_missing_fragment_is_detected(self):
  (self.repo/'libraries/README.md').write_text('## Andere Struktur\n')
  r=guard.inspect(self.repo,self.skill)
  self.assertTrue(any('missing anchor:' in e for e in r['errors']))
 def test_heading_in_code_block_does_not_create_an_anchor(self):
  (self.repo/'libraries/README.md').write_text('```md\n## Komponentenordner\n```\n')
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_valid_file_fragment_and_explicit_id(self):
  (self.repo/'libraries/README.md').write_text('<a id="komponentenordner"></a>\n')
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'PASS_LIMITED')
 def test_html_id_inside_code_block_is_not_an_anchor(self):
  (self.repo/'libraries/README.md').write_text('```html\n<a id="komponentenordner"></a>\n```\n')
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_missing_file_still_fails(self):
  (self.repo/'libraries/README.md').unlink()
  r=guard.inspect(self.repo,self.skill)
  self.assertTrue(any('missing target:' in e for e in r['errors']))
 def test_duplicate_heading_fragment_is_detected(self):
  (self.repo/'libraries/README.md').write_text('## Komponentenordner\n## Komponentenordner\n')
  p=self.repo/'AGENTS.md';p.write_text(p.read_text().replace('#komponentenordner)','#komponentenordner-1)'))
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'PASS_LIMITED')
 def test_missing_deep_work_card_is_detected(self):
  (self.skill/'references/domains/visual.md').unlink()
  self.assertEqual(guard.inspect(self.repo,self.skill)['overall'],'FAIL')
 def test_broken_deep_link_is_detected(self):
  p=self.skill/'references/validation/native.md';p.write_text(p.read_text()+'\n[Missing](missing.md)\n')
  self.assertTrue(any('missing internal route' in e for e in guard.inspect(self.repo,self.skill)['errors']))
 def test_inflated_work_card_is_detected(self):
  p=self.skill/'references/domains/visual.md';p.write_text(p.read_text()+'x'*3001)
  self.assertTrue(any('work-card budget' in e for e in guard.inspect(self.repo,self.skill)['errors']))
 def test_cumulative_route_budget_is_enforced(self):
  import json
  p=self.skill/'assets/context-routes.json';d=json.loads(p.read_text());d['routes']['visual']['maxTotalCharacters']=1;p.write_text(json.dumps(d))
  self.assertTrue(any('cumulative load-route budget' in e for e in guard.inspect(self.repo,self.skill)['errors']))
 def test_default_route_does_not_include_all_domains(self):
  import json
  d=json.loads((self.skill/'assets/context-routes.json').read_text())
  self.assertEqual(d['routes']['visual']['work'],['references/authoring.md','references/domains/visual.md'])
  self.assertNotIn('references/workflow-details.md',sum([d['routes']['visual'][phase] for phase in ['start','work','finish']],[]))
 def test_installed_skill_does_not_depend_on_repo_relative_links(self):
  p=self.skill/'references/domains/visual.md';p.write_text(p.read_text()+'\n[Repo](../../../../libraries/README.md)\n')
  self.assertTrue(any('nonportable' in e for e in guard.inspect(self.repo,self.skill)['errors']))
 def test_eager_deep_import_is_detected(self):
  p=self.skill/'references/validation/native.md';p.write_text(p.read_text()+'\n@other.md\n')
  self.assertTrue(any('eager file import' in e for e in guard.inspect(self.repo,self.skill)['errors']))
if __name__=='__main__':unittest.main()
