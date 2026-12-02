"""Readback is a projection of evidence, not a second selection policy."""
import contextlib
import copy
import importlib.util
import io
import json
import unittest
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('selection_projection_tests',HERE/'choose.py')
choice=importlib.util.module_from_spec(spec);spec.loader.exec_module(choice)

class SelectionViewTests(unittest.TestCase):
    def fixture(self):
        return {'overall':'BLOCKED','release':False,'targetValidationRequired':True,
                'inputs':{'optionCount':30,'searchExplicitlyRequired':None,'selectedLabelEditingAllowed':False},
                'choice':'needs-verification','assessment':{'choice':'needs-verification','X/y~':'requires-audit'},
                'verification':{'components':{'X/y~':{'status':'declared','profile':'declared-only'}},'notChecked':['Browser']},
                'policySource':{'path':'policy.json','sha256':'policyhash'},
                'policyLogic':{'path':'rules.dmn','sha256':'logichash'},
                'contextSource':{'path':'context.json','sha256':'rawhash'},'contextSha256':'canonicalhash'}
    def test_values_unknowns_and_status_remain_evidence_values(self):
        report=self.fixture();before=copy.deepcopy(report);view=choice.selection_view(report)
        self.assertIsNone(view['facts']['searchExplicitlyRequired'])
        self.assertFalse(view['facts']['selectedLabelEditingAllowed'])
        self.assertNotIn('queryEditingAllowed',view['facts'])
        self.assertEqual(view['assessment'],report['assessment'])
        self.assertEqual(view['componentEvidence']['X/y~']['status'],'declared')
        self.assertEqual(view['componentEvidence']['X/y~']['fullReportPointer'],'/verification/components/X~1y~0')
        self.assertEqual(view['sources']['context']['sha256'],'rawhash')
        self.assertEqual(view['sources']['canonicalContextSha256'],'canonicalhash')
        self.assertEqual(report,before)
    def test_cli_projection_does_not_turn_blocked_into_pass(self):
        report=self.fixture();stdout=io.StringIO()
        with contextlib.redirect_stdout(stdout):choice.emit(report,HERE,summary_extra={'selectionEvidence':choice.selection_view(report)})
        summary=json.loads(stdout.getvalue())
        self.assertEqual(summary['overall'],'BLOCKED');self.assertFalse(summary['release'])
        self.assertTrue(summary['targetValidationRequired'])
        self.assertEqual(summary['selectionEvidence']['notChecked'],['Browser'])
    def test_failure_diagnostic_survives_empty_projection(self):
        result={'overall':'FAIL','release':False,'diagnostic':{'code':'BAD_SOURCE','detail':'source mismatch'}};stdout=io.StringIO()
        with contextlib.redirect_stdout(stdout):choice.emit(result,HERE,summary_extra={'selectionEvidence':choice.selection_view(result)})
        summary=json.loads(stdout.getvalue());self.assertEqual(summary['overall'],'FAIL')
        self.assertEqual(summary['diagnostic']['code'],'BAD_SOURCE')
        self.assertEqual(summary['selectionEvidence']['facts'],{})
    def test_summary_extension_cannot_override_status(self):
        with self.assertRaisesRegex(ValueError,'override'):choice.emit(self.fixture(),HERE,summary_extra={'overall':'PASS'})
if __name__=='__main__':unittest.main()
