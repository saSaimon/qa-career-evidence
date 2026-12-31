import json,unittest
from pathlib import Path
from unittest.mock import patch
from orchestrate import catalogue,required,run,choose
ticket=json.loads((Path(__file__).resolve().parents[1]/"ticket.json").read_text())
class OrchestratorTests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(run(ticket)["summary"],{"scheduled":16,"passed":16,"failed":0,"errors":0,"gate":"PASS"})
    def test_mutations(self):
        for m in ("tenant","false_success","duplicate_charge","silent_write","all"):
            with self.subTest(m=m):
                s=run(ticket,mutation=m)["summary"]
                self.assertEqual(s["gate"],"BLOCKED")
                self.assertGreater(s["failed"],0)
                self.assertEqual(s["errors"],0)
    def test_mandatory_criteria(self):
        with self.assertRaises(ValueError):required({"criteria":["AC1"]},catalogue())
    def test_planner_fallback(self):
        with patch("orchestrate.urlopen",side_effect=OSError):
            ids,meta=choose(ticket,catalogue(),"ollama","demo")
        self.assertEqual(len(ids),16);self.assertEqual(meta["status"],"fallback")
    def test_silent_write_oracle(self):
        row=next(r for r in run(ticket,mutation="silent_write")["rows"] if r["id"]=="M11")
        self.assertEqual(row["verdict"],"FAIL")
        self.assertFalse(row["state_match"])
    def test_duplicate_charge_oracle(self):
        row=next(r for r in run(ticket,mutation="duplicate_charge")["rows"] if r["id"]=="M10")
        self.assertEqual(row["verdict"],"FAIL")
        self.assertFalse(row["state_match"])
