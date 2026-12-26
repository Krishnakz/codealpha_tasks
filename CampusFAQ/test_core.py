import unittest
from core import FAQIndex, default_kb, parse_kb

class CampusFAQTests(unittest.TestCase):
    def setUp(self):
        self.index=FAQIndex(default_kb())
    def test_exact_and_paraphrase(self):
        answer=self.index.ask("library membership")
        self.assertIsNotNone(answer.question)
        self.assertIn("library",answer.question.lower())
        self.assertGreater(answer.score,.85)
    def test_unknown(self):
        self.assertIsNone(self.index.ask("quantum gravitational singularity").question)
    def test_bad_json(self):
        with self.assertRaises(ValueError):
            parse_kb('[{"id":"a"}]')
    def test_empty(self):
        with self.assertRaises(ValueError):
            self.index.ask(" ")
if __name__=="__main__":
    unittest.main()
