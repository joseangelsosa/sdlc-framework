from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publication_semver as semver


class SemverTests(unittest.TestCase):
    def test_stable_numeric_order_and_invalid_tags(self):
        tags = ["v1.9.0", "v1.10.0", "v2.0.0-rc.1", "v3.0.0+build",
                "v04.0.0", "1.20.0", "v1.10.0^{}", "other"]
        self.assertEqual(semver.latest(tags), "v1.10.0")
        self.assertIsNone(semver.latest(["v1.0.0-rc.1"]))

    def test_proposals_and_initial_version(self):
        for kind, expected in [("major", "v2.0.0"), ("minor", "v1.5.0"), ("patch", "v1.4.3")]:
            self.assertEqual(semver.propose("v1.4.2", kind), expected)
        for kind, expected in [("major", "v1.0.0"), ("minor", "v0.1.0"), ("patch", "v0.0.1")]:
            with self.subTest(initial=kind):
                self.assertEqual(semver.propose(None, kind), expected)
        with self.assertRaises(ValueError):
            semver.propose(None, "unknown")

    def test_validation_and_collisions(self):
        self.assertEqual(semver.validate("v2.0.0", "v1.0.0", set(), set()), "v2.0.0")
        for version in ("v1.0.0", "v0.9.9", "v01.0.0", "v2.0.0-rc.1", "2.0.0"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                semver.validate(version, "v1.0.0", set(), set())
        for local, remote in [({"v2.0.0"}, set()), (set(), {"v2.0.0"})]:
            with self.assertRaises(ValueError):
                semver.validate("v2.0.0", "v1.0.0", local, remote)

    def test_classification(self):
        self.assertEqual(semver.classify(["fix: bug", "feat: feature"]), "minor")
        self.assertEqual(semver.classify(["feat!: new API", "fix: bug"]), "major")
        self.assertEqual(semver.classify(["refactor: API\n\nBREAKING CHANGE: incompatible"]), "major")
        self.assertEqual(semver.classify(["fix(scope): bug"]), "patch")
        self.assertIsNone(semver.classify(["unclassified change", "fix: bug"]))
