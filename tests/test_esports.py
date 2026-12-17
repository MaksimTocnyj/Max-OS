import importlib.util
import unittest
from pathlib import Path
MODULE_PATH=Path(__file__).resolve().parents[1]/"evolution"/"esports.py"
SPEC=importlib.util.spec_from_file_location("gene_esports",MODULE_PATH)
esports=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(esports)

class GeneEsportsTests(unittest.TestCase):
 def setUp(self):
  self.peers=[esports.DevicePeer("pc-1","pc",True,2,True),esports.DevicePeer("phone-1","phone",True,1,True),esports.DevicePeer("watch-1","watch",True,3,True)]
 def test_match_confirmation_required(self):
  self.assertEqual(esports.select_phenotype("max_stability",self.peers)["status"],"confirmation_required")
 def test_three_device_quorum(self):
  r=esports.select_phenotype("max_stability",self.peers,match_confirmed_by_user=True)
  self.assertEqual(r["state"],"colony_tournament")
  self.assertEqual(len(r["devices"]),3)
 def test_stale_and_unauthenticated_peers_ignored(self):
  peers=[esports.DevicePeer("pc","pc",True,60),esports.DevicePeer("phone","phone",False,1),esports.DevicePeer("watch","watch",True,1)]
  r=esports.select_phenotype("max_focus",peers,match_confirmed_by_user=True)
  self.assertEqual(r["state"],"solo_tournament")
  self.assertFalse(r["quorum"])
 def test_battery_profile_needs_no_quorum(self):
  self.assertEqual(esports.select_phenotype("max_battery",[])["status"],"proposed")
 def test_unknown_profile_rejected(self):
  with self.assertRaises(ValueError): esports.select_phenotype("godmode",self.peers)
 def test_safety_invariants(self):
  r=esports.select_phenotype("max_fps",self.peers,match_confirmed_by_user=True)
  self.assertIn("never_disable_thermal_protection",r["safety_invariants"])
  self.assertIn("never_disable_security_updates_permanently",r["safety_invariants"])

if __name__=="__main__": unittest.main()
