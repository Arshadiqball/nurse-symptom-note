import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "nurse-symptom-note" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "nurse-symptom-note" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_nurse_symptom_note", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'anchor': 'sore throat',
 'fact': 'for Ada',
 'draft': 'Ada has a sore throat today. Please call me about the sore throat for Ada, day 2.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("digit" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
