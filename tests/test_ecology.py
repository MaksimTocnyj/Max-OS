import importlib.util
import unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"evolution"/"ecology.py"
S=importlib.util.spec_from_file_location("gene_ecology",P)
ecology=importlib.util.module_from_spec(S); S.loader.exec_module(ecology)

class GeneEcologyTests(unittest.TestCase):
 def test_epigenetic_expression_does_not_mutate_genome(self):
  g={"schema_version":2,"modules":{"x":{"traits":{"a":1}}}}
  out=ecology.express_genes(g,"tournament")
  self.assertFalse(out["genome_mutated"]); self.assertEqual(g["modules"]["x"]["traits"]["a"],1)
 def test_unknown_context_rejected(self):
  with self.assertRaises(ValueError): ecology.express_genes({},"random")
 def test_untrusted_gene_stays_inert(self):
  r=ecology.quarantine_gene({"gene_id":"power.save","abi":"v1","capabilities":["power"]},False,"v1")
  self.assertEqual(r["status"],"quarantined"); self.assertFalse(r["executable"])
 def test_protected_gene_rejected(self):
  r=ecology.quarantine_gene({"gene_id":"kernel.patch","abi":"v1","capabilities":["kernel"]},True,"v1")
  self.assertEqual(r["status"],"rejected")
 def test_metabolic_budget_throttles_lower_priority(self):
  r=ecology.metabolic_budget({"game":{"cpu":8},"chat":{"cpu":5}},{"cpu":10},{"game":10,"chat":1})
  self.assertEqual(r["cpu"]["allocations"]["game"]["granted"],8)
  self.assertTrue(r["cpu"]["allocations"]["chat"]["throttled"])
 def test_fossil_respects_red_list(self):
  self.assertEqual(ecology.fossilize_module("my.widget",{"red_list":True},set())["status"],"protected")
 def test_symbiogenesis_keeps_parents(self):
  r=ecology.symbiogenesis([{"id":"calendar","capabilities":["date"]},{"id":"notes","capabilities":["text"]}],"chronicle")
  self.assertFalse(r["parents_modified"]); self.assertEqual(r["capabilities"],["date","text"])
 def test_pareto_front_keeps_tradeoffs(self):
  items=[{"id":"fps","fps":100,"battery":40},{"id":"eco","fps":70,"battery":90},{"id":"bad","fps":60,"battery":100}]
  self.assertEqual({x["id"] for x in ecology.pareto_front(items,("fps",),("battery",))},{"fps","eco"})
 def test_dream_cycle_never_auto_applies(self):
  r=ecology.dream_candidate({"id":"m1"},True,True)
  self.assertEqual(r["status"],"ready_for_review"); self.assertFalse(r["auto_applied"])
 def test_hormesis_is_opt_in_idle_and_plugged(self):
  self.assertFalse(ecology.weekly_hormesis_plan(8,True,True,False)["run_now"])
  self.assertTrue(ecology.weekly_hormesis_plan(8,True,True,True)["run_now"])
 def test_immune_memory_quarantines_known_failure(self):
  self.assertEqual(ecology.immune_decision("abc",{"abc"})["decision"],"quarantine_and_rollback")

 def test_presence_beacon_has_no_raw_sensor_data(self):
  b=ecology.make_presence_beacon("pc-1","pc",["gpu.compute"],"high","busy")
  self.assertFalse(b["raw_sensor_data_included"])
  self.assertTrue(ecology.accept_presence_beacon(b,True,3)["accepted"])
  self.assertFalse(ecology.accept_presence_beacon(b,False,3)["accepted"])
 def test_stale_beacon_is_rejected(self):
  b=ecology.make_presence_beacon("watch-1","watch",["heart_rate"],"medium","idle",ttl_seconds=10)
  self.assertFalse(ecology.accept_presence_beacon(b,True,11)["accepted"])
 def test_gene_transfer_requires_sandbox_and_owner_approval(self):
  p={"gene_id":"power.save","abi":"v1","capabilities":["power"]}
  r=ecology.horizontal_gene_transfer(p,authenticated=True,signature_valid=True,
      supported_abi="v1",sandbox_passed=True,owner_approved=False)
  self.assertEqual(r["status"],"quarantined")
  self.assertEqual(r["activation"],"awaiting_owner")
  self.assertFalse(r["executable"])
 def test_gene_transfer_stages_only_after_all_checks(self):
  p={"gene_id":"power.save","abi":"v1","capabilities":["power"]}
  r=ecology.horizontal_gene_transfer(p,authenticated=True,signature_valid=True,
      supported_abi="v1",sandbox_passed=True,owner_approved=True)
  self.assertEqual(r["status"],"staged")
  self.assertFalse(r["executable"])
 def test_protected_capability_cannot_transfer(self):
  p={"gene_id":"kernel.patch","abi":"v1","capabilities":["kernel"]}
  r=ecology.horizontal_gene_transfer(p,authenticated=True,signature_valid=True,
      supported_abi="v1",sandbox_passed=True,owner_approved=True)
  self.assertEqual(r["status"],"rejected")
 def test_fitness_vector_rejects_untrusted_dimensions(self):
  with self.assertRaises(ValueError): ecology.fitness_vector({"secret":1})

if __name__=="__main__": unittest.main()
