"""Planner must neither omit mandatory tests nor invent routes."""
import json,unittest
from pathlib import Path
from orchestrate_v2 import validate_plan,execute
ROOT=Path(__file__).resolve().parents[1]
CASES=json.loads((ROOT/"matrix-v2.json").read_text())
TICKET=json.loads((ROOT/"ticket-v2.json").read_text())
IDS=[c["id"] for c in CASES]
class PlannerV2(unittest.TestCase):
    def test_complete_plan(self):self.assertEqual(validate_plan(TICKET,CASES),IDS)
    def test_reorder_allowed(self):self.assertEqual(validate_plan(TICKET,CASES,IDS[::-1]),IDS[::-1])
    def test_missing_rejected(self):
        with self.assertRaises(ValueError):validate_plan(TICKET,CASES,IDS[:-1])
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):validate_plan(TICKET,CASES,IDS+[IDS[0]])
    def test_unknown_rejected(self):
        with self.assertRaises(ValueError):validate_plan(TICKET,CASES,IDS[:-1]+["MV2-999"])
    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):validate_plan(TICKET,CASES,IDS[:-1]+[{"id":IDS[-1]}])
    def test_missing_criterion(self):
        with self.assertRaises(ValueError):validate_plan(dict(TICKET,criteria=TICKET["criteria"][:-1]),CASES)
    def test_duplicate_criterion(self):
        with self.assertRaises(ValueError):validate_plan(dict(TICKET,criteria=TICKET["criteria"]+[TICKET["criteria"][0]]),CASES)
    def test_duplicate_catalogue_row(self):
        with self.assertRaises(ValueError):validate_plan(TICKET,CASES+[CASES[0]])
    def test_distinct_scenarios(self):
        signatures=[json.dumps([{k:v for k,v in s.items() if k not in ("status","response","state")} for s in c["steps"]],sort_keys=True) for c in CASES]
        self.assertEqual(len(signatures),len(set(signatures)))
        self.assertTrue(200<=len(signatures)<=300)
if __name__=="__main__":unittest.main()
