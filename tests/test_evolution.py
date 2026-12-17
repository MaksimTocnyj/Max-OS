import copy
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

    def test_camera_usage_creates_suggestion_only(self):
        proposal = engine.propose(self.genome, {"launch_counts": {"camera": 8, "browser": 2}})
        self.assertEqual(proposal["status"], "pending_approval")
        self.assertTrue(proposal["suggestions"])
        self.assertEqual(self.genome["modules"]["ui.launcher"]["traits"]["widget_suggestions"], True)

    def test_apply_changes_only_allowlisted_trait(self):
        proposal = {
            "status": "pending_approval",
            "suggestions": [{
                "module": "ui.launcher",
                "trait": "grid_columns",
                "to": 5
            }]
        }
        updated = engine.apply(self.genome, proposal)
        self.assertEqual(updated["modules"]["ui.launcher"]["traits"]["grid_columns"], 5)
        self.assertEqual(self.genome["modules"]["ui.launcher"]["traits"]["grid_columns"], 4)

    def test_security_module_is_not_mutable(self):
        proposal = {
            "status": "pending_approval",
            "suggestions": [{
                "module": "defender.policy",
                "trait": "protection_level",
                "to": "off"
            }]
        }
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)

    def test_out_of_range_value_is_rejected(self):
        proposal = {
            "status": "pending_approval",
            "suggestions": [{
                "module": "ui.launcher",
                "trait": "grid_columns",
                "to": 99
            }]
        }
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)


if __name__ == "__main__":
    unittest.main()
