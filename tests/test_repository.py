import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_catalog import build

class RepositoryTests(unittest.TestCase):
    def test_entries_have_metadata(self):
        items = build()["items"]
        self.assertTrue(items)
        for item in items:
            self.assertEqual(item["name"], pathlib.Path(item["path"]).parent.name)
            self.assertTrue(item["description"])
    def test_types(self):
        self.assertEqual({x["type"] for x in build()["items"]}, {"skill", "agent"})

if __name__ == "__main__":
    unittest.main()
