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

    def test_usage_creates_bounded_suggestions_without_mutating_genome(self):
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

    def test_security_and_kernel_modules_are_not_mutable(self):
        for module, trait, value in (
            ("defender.policy", "protection_level", "off"),
            ("kernel", "scheduler", "experimental"),
        ):
            with self.subTest(module=module):
                proposal = {"status": "pending_approval", "suggestions": [{
                    "module": module, "trait": trait, "to": value
                }]}
                with self.assertRaises(ValueError):
                    engine.apply(self.genome, proposal)

    def test_out_of_range_value_is_rejected(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "ui.launcher", "trait": "grid_columns", "to": 99
        }]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)

    def test_boolean_is_not_accepted_as_integer(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "ui.launcher", "trait": "grid_columns", "to": True
        }]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)

    def test_negative_or_non_integer_telemetry_is_rejected(self):
        for value in (-1, 1.5, True, "4"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    engine.propose(self.genome, {"launch_counts": {"camera": value}})

    def test_proposal_limit_is_enforced(self):
        proposal = {"status": "pending_approval", "suggestions": [
            {"module": "ui.launcher", "trait": "camera_shortcut", "to": True},
            {"module": "ui.launcher", "trait": "calendar_widget_pinned", "to": True},
            {"module": "ui.launcher", "trait": "grid_columns", "to": 5},
        ]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)

    def test_unknown_traits_are_rejected(self):
        proposal = {"status": "pending_approval", "suggestions": [{
            "module": "ui.launcher", "trait": "execute_shell", "to": True
        }]}
        with self.assertRaises(ValueError):
            engine.apply(self.genome, proposal)


if __name__ == "__main__":
    unittest.main()
