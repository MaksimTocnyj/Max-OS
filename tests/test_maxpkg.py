"""Tests for the draft MAX package builder and validator."""
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "tools" / "maxpkg_build.py"
VALIDATOR = ROOT / "tools" / "maxpkg_validate.py"

MANIFEST = {
    "format": "max", "format_version": "0.1",
    "app_id": "org.maxos.tests.sample", "name": "Sample",
    "version": "0.1.0", "entry": "payload/app.elf",
    "abi": "max-native-x86_64", "permissions": []
}


class PackageToolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "sample"
        (self.source / "payload").mkdir(parents=True)
        (self.source / "manifest.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
        (self.source / "payload" / "app.elf").write_bytes(b"not-a-real-executable")
        self.output = self.root / "Sample.max"

    def tearDown(self):
        self.temp.cleanup()

    def run_tool(self, tool, *args):
        return subprocess.run([sys.executable, str(tool), *map(str, args)],
                              capture_output=True, text=True, check=False)

    def test_build_then_validate(self):
        built = self.run_tool(BUILDER, self.source, "--output", self.output)
        self.assertEqual(built.returncode, 0, built.stderr)
        checked = self.run_tool(VALIDATOR, self.output)
        self.assertEqual(checked.returncode, 0, checked.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(set(archive.namelist()), {"manifest.json", "payload/app.elf"})

    def test_builder_rejects_missing_entry(self):
        bad = dict(MANIFEST, entry="payload/missing.elf")
        (self.source / "manifest.json").write_text(json.dumps(bad), encoding="utf-8")
        result = self.run_tool(BUILDER, self.source, "--output", self.output)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_validator_rejects_parent_traversal(self):
        with zipfile.ZipFile(self.output, "w") as archive:
            archive.writestr("manifest.json", json.dumps(MANIFEST))
            archive.writestr("../escape", "bad")
            archive.writestr("payload/app.elf", b"x")
        result = self.run_tool(VALIDATOR, self.output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsafe path", result.stderr)


if __name__ == "__main__":
    unittest.main()
