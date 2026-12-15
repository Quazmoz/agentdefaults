"""Focused review-only utility regression tests. Run with python3 scripts/test-review-privacy-inventory.py."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("privacy_review", Path(__file__).with_name("review-privacy-inventory.py"))
review = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(review)
ANDROID = "http://schemas.android.com/apk/res/android"


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.variant = {
            "id": "phone", "source_revision": "source", "verification_status": "static",
            "release_manifest": {"status": "unverified", "permissions": None, "evidence": []},
            "disclosure_resources": [],
        }

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return target

    def catalog(self, directory, keys, content, name="strings.xml"):
        path = directory + "/" + name
        self.write(path, "<resources>" + content + "</resources>")
        self.variant["disclosure_resources"].append({"path": path, "keys": keys})

    def run_review(self, current=None, previous=None):
        return review.review(self.root, {"schema_version": 1, "variants": [self.variant]},
                             {"phone": current} if current else {},
                             {"phone": previous} if previous else {}, {}, {})

    def manifest(self, name, body, extra=""):
        return self.write(name, f'<manifest xmlns:android="{ANDROID}" {extra}>{body}</manifest>')

    def issues(self, findings):
        return [message for level, _, message in findings if level == "REVIEW"]

    def test_missing_evidence_is_not_verified(self):
        results = self.run_review()
        self.assertFalse(self.issues(results))
        self.assertTrue(any(level == "UNVERIFIED" and "manifest" in message for level, _, message in results))

    def test_partial_translation_detected_even_if_inventory_omits_key(self):
        self.catalog("res/values", ["a", "b"], '<string name="a">A</string><string name="b">B</string>')
        self.catalog("res/values-es", ["a"], '<string name="a">A</string>')
        self.assertTrue(any("missing inventoried default key b" in x for x in self.issues(self.run_review())))

    def test_split_catalogs_and_format_parity(self):
        for directory in ("res/values", "res/values-es"):
            self.catalog(directory, ["a"], '<string name="a">A %1$s</string>')
            self.catalog(directory, ["b"], '<string name="b">B</string>', "strings_extra.xml")
        self.assertFalse(self.issues(self.run_review()))
        self.write("res/values-es/strings.xml", '<resources><string name="a">A %1$d</string></resources>')
        self.assertTrue(any("format mismatch" in x for x in self.issues(self.run_review())))

    def test_duplicate_inventory_and_split_resource(self):
        self.catalog("res/values", ["a"], '<string name="a">A</string>')
        self.catalog("res/values", ["a"], '<string name="a">A</string>', "extra.xml")
        self.variant["disclosure_resources"].append(self.variant["disclosure_resources"][0])
        issues = self.issues(self.run_review())
        self.assertTrue(any("duplicate inventory" in x for x in issues))
        self.assertTrue(any("duplicate inventoried string" in x for x in issues))

    def test_unresolved_source_manifest_rejected(self):
        source = self.manifest("source.xml", '<uses-permission android:name="android.permission.INTERNET" tools:node="remove"/>',
                               'xmlns:tools="http://schemas.android.com/tools"')
        self.assertTrue(any("resolved permission evidence" in x for x in self.issues(self.run_review(source))))

    def test_protected_binding_is_not_a_requested_permission(self):
        old = self.manifest("old.xml", '<application><service android:name=".Service" android:permission="android.permission.BIND_VPN_SERVICE"/></application>')
        current = self.manifest("current.xml", '<application><service android:name=".Service" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"/></application>')
        _, names = review.manifest_entries(current)
        self.assertEqual(set(), names)
        self.assertTrue(any("protected component" in x for x in self.issues(self.run_review(current, old))))

    def test_verified_manifest_needs_evidence_and_permission_list(self):
        self.variant["release_manifest"]["status"] = "verified"
        self.assertTrue(any("lacks permission list or evidence" in x for x in self.issues(self.run_review())))

    def test_unverified_manifest_cannot_assert_release_permissions(self):
        self.variant["release_manifest"]["permissions"] = []
        self.assertTrue(any("must not assert" in x for x in self.issues(self.run_review())))


if __name__ == "__main__":
    unittest.main()
