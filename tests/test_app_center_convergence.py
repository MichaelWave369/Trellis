"""Convergence profile is a review-only public catalog, never an installer."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ConvergenceCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "app-center" / "catalog.json").read_text(encoding="utf-8"))
        self.profile = self.catalog["convergence_profile"]
        self.apps = {app["id"]: app for app in self.catalog["apps"]}

    def test_groups_are_unique_and_complete(self):
        self.assertEqual(self.profile["schema_version"], "trellis.phios-convergence.v0.1")
        self.assertEqual(len(self.profile["groups"]), 9)
        names = [name for members in self.profile["groups"].values() for name in members]
        self.assertEqual(len(names), 77)
        self.assertEqual(len({name.casefold() for name in names}), len(names))
        self.assertEqual(self.profile["supplemented_entries"], 30)
        self.assertEqual(self.profile["groups"]["01 Foundation"], ["PhiOS", "Trellis"])

    def test_every_selected_entry_is_public_source_review_only(self):
        expected = set()
        for group, members in self.profile["groups"].items():
            for name in members:
                expected.add(name)
                with self.subTest(name=name):
                    app = self.apps["phi:" + name]
                    self.assertEqual(app["kind"], "phi_repo")
                    self.assertEqual(app["status"], "review_required")
                    self.assertEqual(app["platforms"], ["phios"])
                    self.assertEqual(app["repo"], "MichaelWave369/" + name)
                    self.assertEqual(app["source"], "https://github.com/MichaelWave369/" + name)
                    self.assertEqual(app["category"], "Φ Convergence · " + group)
                    self.assertFalse(app.get("archived", False))
                    self.assertNotIn("package_id", app)
        self.assertEqual(expected, {a["name"] for a in self.apps.values() if a["category"].startswith("Φ Convergence · ")})

    def test_native_install_baseline_unmodified(self):
        self.assertEqual({a["package_id"] for a in self.apps.values() if a["kind"] == "trellis"},
                         {"overstrings-cli", "vineyard-core", "tiekat-pulse"})

if __name__ == "__main__":
    unittest.main()
