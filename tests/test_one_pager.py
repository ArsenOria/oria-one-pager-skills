import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
EXAMPLES = REPO / "examples"
BRIEF = REPO / "skills/decision-one-pager/scripts/build_one_pager.py"
AUDIT = REPO / "skills/one-pager-readiness/scripts/check_readiness.py"


class OnePagerTest(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.input_path = Path(self.scratch.name) / "pack.json"
        self.pack = json.loads((EXAMPLES / "workshop-slots.json").read_text(encoding="utf-8"))

    def cli(self, script, path):
        return subprocess.run([sys.executable, "-B", str(script), str(path)], capture_output=True, check=False)

    def run_pack(self, script):
        self.input_path.write_text(json.dumps(self.pack), encoding="utf-8")
        result = self.cli(script, self.input_path)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        return result.stdout.decode()

    def assert_rejected(self, error_text):
        for script in (BRIEF, AUDIT):
            with self.subTest(script=script.name):
                result = self.cli(script, self.input_path)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(error_text, result.stderr.decode())

    def test_examples_are_exact_outputs(self):
        for prefix, example in (("library", "library-hold-pilot.json"), ("workshop", "workshop-slots.json")):
            for script, suffix in ((BRIEF, "one-pager"), (AUDIT, "readiness")):
                with self.subTest(example=example, script=script.name):
                    result = self.cli(script, EXAMPLES / example)
                    self.assertEqual(result.returncode, 0, result.stderr.decode())
                    self.assertEqual(result.stdout, (EXAMPLES / f"{prefix}-{suffix}.md").read_bytes())

    def test_selection_keeps_supplied_order(self):
        self.pack["options"].reverse()
        brief = self.run_pack(BRIEF)
        self.assertLess(brief.index("OPT-THU"), brief.index("OPT-TUE"))
        self.assertIn("**Authored recommendation:** Not supplied", brief)
        self.assertIn("Ready for review", self.run_pack(AUDIT))

    def test_default_approval_needs_an_authored_recommendation(self):
        del self.pack["decision_mode"]
        report = self.run_pack(AUDIT)
        self.assertIn("**Decision type:** Approval", report)
        self.assertIn("**Authored recommendation** is missing", report)

    def test_one_option_can_be_ready_for_approval(self):
        self.pack["decision_mode"] = "approval"
        self.pack["options"] = self.pack["options"][:1]
        self.pack["recommendation"] = "OPT-TUE"
        self.assertIn("Ready for review", self.run_pack(AUDIT))

    def test_selection_needs_two_options(self):
        self.pack["options"] = self.pack["options"][:1]
        self.assertIn("Selection requires at least two supplied options.", self.run_pack(AUDIT))

    def test_dangling_recommendation_stays_visible(self):
        self.pack["recommendation"] = "UNKNOWN"
        self.assertIn("UNKNOWN` (option record missing)", self.run_pack(BRIEF))
        self.assertIn("UNKNOWN` refers to a missing option.", self.run_pack(AUDIT))

    def test_null_decision_fields_are_listed_separately(self):
        self.pack["decision_owner"] = None
        self.pack["decide_by"] = None
        self.pack["ask"] = None
        self.assertIn("**Decision due:** Not supplied", self.run_pack(BRIEF))
        report = self.run_pack(AUDIT)
        self.assertIn("**Decision owner** is missing.", report)
        self.assertIn("**Decision due** is missing.", report)
        self.assertIn("**Decision requested** is missing.", report)

    def test_one_sourced_ref_does_not_hide_two_reference_gaps(self):
        self.pack["options"][0]["evidence_ids"].extend(["E-UNSOURCED", "E-UNKNOWN"])
        self.pack["evidence"].append({"id": "E-UNSOURCED", "statement": "UNSUPPORTED_SENTINEL", "source": None})
        brief = self.run_pack(BRIEF)
        self.assertIn("E-UNSOURCED` (source missing)", brief)
        self.assertIn("E-UNKNOWN` (record missing)", brief)
        self.assertNotIn("UNSUPPORTED_SENTINEL", brief)
        report = self.run_pack(AUDIT)
        self.assertIn("E-UNSOURCED` without a source", report)
        self.assertIn("references missing evidence `E-UNKNOWN`", report)

    def test_option_without_references_needs_evidence(self):
        self.pack["options"][0]["evidence_ids"] = []
        self.assertIn("OPT-TUE` has no evidence references.", self.run_pack(AUDIT))

    def test_open_blockers_and_disclosed_limitations(self):
        self.pack["blockers"].append({"id":"B-ONE","description":"Confirm staffing","status":"open"})
        self.pack["limitations"] = [{"id":"L-ONE","description":"Single site"}]
        report = self.run_pack(AUDIT)
        self.assertIn("Blocker `B-ONE` remains open: Confirm staffing", report)
        self.assertNotIn("B-ROOM", report)
        self.assertIn("L-ONE`: Single site", report)
        self.pack["blockers"][-1]["status"] = "resolved"
        self.assertIn("Ready for review", self.run_pack(AUDIT))

    def test_markup_is_rendered_literally(self):
        self.pack["project"] = "<b>North & South</b> [schedule]"
        result = self.run_pack(BRIEF)
        self.assertIn("&lt;b&gt;North &amp; South&lt;/b&gt;", result)
        self.assertIn(r"\[schedule\]", result)
        self.assertNotIn("<b>", result)

    def test_duplicate_ids_reject(self):
        self.pack["options"].append(self.pack["options"][0])
        self.input_path.write_text(json.dumps(self.pack), encoding="utf-8")
        self.assert_rejected("repeats an ID")

    def test_invalid_calendar_dates_reject(self):
        self.pack["decide_by"] = "2027-02-29"
        self.input_path.write_text(json.dumps(self.pack), encoding="utf-8")
        self.assert_rejected("valid YYYY-MM-DD")

    def test_duplicate_json_keys_reject(self):
        self.input_path.write_text('{"project":"a","project":"b"}', encoding="utf-8")
        self.assert_rejected("duplicate JSON key")

    def test_invalid_utf8_rejects(self):
        self.input_path.write_bytes(bytes([255]))
        self.assert_rejected("readable UTF-8")


if __name__ == "__main__":
    unittest.main()
