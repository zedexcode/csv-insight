import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from csv_insight import profile, render
SAMPLE = os.path.join(os.path.dirname(__file__), "..", "sample.csv")
class T(unittest.TestCase):
    def test_rows(self): self.assertEqual(profile(SAMPLE)["rows"], 4)
    def test_numeric_mean(self):
        age = [c for c in profile(SAMPLE)["columns"] if c["name"]=="age"][0]
        self.assertEqual(age["kind"], "numeric"); self.assertAlmostEqual(age["mean"], 25.5)
    def test_render(self): self.assertIn("Rows: 4", render(profile(SAMPLE)))
if __name__ == "__main__": unittest.main()
