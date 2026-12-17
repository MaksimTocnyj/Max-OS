import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "evolution" / "engine.py"
SPEC = importlib.util.spec_from_file_location("max_evolution_engine", MODULE_PATH)
engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(engine)


class EvolutionEngineTests(unittest.TestCase):
    def setUp(self):
        self.genome = engine.load_json(engine.GENOME, {})

    def test_usage_creates_suggestions_without_mutating_genome(self):
        usage = {
            "launch_counts": {"camera": 8, "browser": 2},
            "widget_opens": {"calendar": 12, "notes": 2},
        }
        proposal = engine.propose(self.genome, usage)
        self.assertEqual(proposal["status"], "pending_approval")
        self.assertEqual(len(proposal["suggestions"]), 2)
        self.assertFalse(self.genome["modules"]["ui.launcher"]["traits"]["camera_shortcut"])

    def test_apply_changes_only_allowlisted_trait(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "ui.launcher", "trait": "grid_columns", "to": 5
        }]}
        updated = engine.apply(self.genome, proposal)
        self.assertEqual(updated["modules"]["ui.launcher"]["traits"]["grid_columns"], 5)
        self.assertEqual(self.genome["modules"]["ui.launcher"]["traits"]["grid_columns"], 4)

    def test_security_module_is_not_mutable(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "defender.policy", "trait": "protection_level", "to": "off"
        }]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)

    def test_out_of_range_value_is_rejected(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "ui.launcher", "trait": "grid_columns", "to": 99
        }]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)


if __name__ == "__main__":
    unittest.main()
