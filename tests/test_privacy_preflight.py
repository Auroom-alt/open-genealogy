from pathlib import Path
import tempfile
import unittest

from tools.privacy_preflight import inspect_tree

class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_clean_synthetic(self):
        self.write("README.md", "PERSON-A in SOURCE-001")
        self.assertEqual(inspect_tree(self.root), [])

    def test_private_paths(self):
        self.write("data/sample.ged", "synthetic")
        self.assertTrue(any("unreviewed filename" in p for p in inspect_tree(self.root)))

    def test_documentation_allowlist(self):
        self.write("docs/RESEARCH_METHODS.md", "Synthetic method")
        self.write("docs/REPOSITORIES.md", "https://example.invalid/")
        self.write("docs/HISTORICAL_DATES.md", "Synthetic date")
        self.assertEqual(inspect_tree(self.root), [])
        self.write("docs/private-report.md", "synthetic fixture")
        self.assertTrue(any("unreviewed filename" in p for p in inspect_tree(self.root)))

    def test_contact_and_token(self):
        self.write("README.md", "demo" + "@" + "example.invalid\n"
                   + "ghp_" + "X" * 25 + "\n"
                   + "+" + str(555) + " 010 " + str(1234))
        issues = inspect_tree(self.root)
        self.assertTrue(any("email" in p for p in issues))
        self.assertTrue(any("token" in p for p in issues))
        self.assertTrue(any("phone" in p for p in issues))
        self.assertFalse(any("example.invalid" in p for p in issues))

    def test_symlink(self):
        self.write("SECURITY.md", "safe")
        (self.root / "README.md").symlink_to("SECURITY.md")
        self.assertTrue(any("symbolic link" in p for p in inspect_tree(self.root)))

    def test_unknown_text_and_encoding(self):
        self.write("unknown.md", "synthetic")
        (self.root / "README.md").write_bytes(bytes([255]))
        issues = inspect_tree(self.root)
        self.assertTrue(any("unreviewed filename" in p for p in issues))
        self.assertTrue(any("not readable" in p for p in issues))

if __name__ == "__main__":
    unittest.main()
