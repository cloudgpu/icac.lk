import unittest
from research import load_sources, validate

class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.sources = load_sources()
        self.brief = dict(summary="Compare workloads", source_ids=["A", "B"], needs_review=False)
    def test_sources(self):
        self.assertEqual(set(self.sources), {"A", "B", "C"})
    def test_valid(self):
        self.assertTrue(validate(self.brief, self.sources)["needs_review"])
    def test_unknown(self):
        with self.assertRaises(ValueError):
            validate(dict(self.brief, source_ids=["Z"]), self.sources)
    def test_empty(self):
        with self.assertRaises(ValueError):
            validate(dict(self.brief, source_ids=[]), self.sources)
    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            validate(dict(self.brief, needs_review="false"), self.sources)
    def test_blank_summary(self):
        with self.assertRaises(ValueError):
            validate(dict(self.brief, summary=" "), self.sources)

if __name__ == "__main__": unittest.main()
