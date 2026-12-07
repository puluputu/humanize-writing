import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_tells import analyze

class AuditTests(unittest.TestCase):
    def test_empty_text(self):
        result = analyze("")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual(result["sentence_lengths"]["count"], 0)

    def test_finds_review_patterns(self):
        text = ("This is not just a tool, but a workflow. "
                "It helps, highlighting the issue. "
                "In today's fast-paced world, people write.")
        result = analyze(text)
        self.assertIn("contrastive_pivots", result["pattern_hits"])
        self.assertIn("trailing_participial_clauses", result["pattern_hits"])
        self.assertIn("stock_phrases", result["pattern_hits"])

    def test_ignores_code_block_for_prose_checks(self):
        result = analyze("Normal sentence.\n```\nThis is not just code, but code.\n```")
        self.assertNotIn("contrastive_pivots", result["pattern_hits"])

    def test_bullets(self):
        result = analyze("- **Thing**: detail\n- plain item")
        self.assertEqual(result["bullets"]["total"], 2)
        self.assertEqual(result["bullets"]["bold_labeled"], 1)

if __name__ == "__main__":
    unittest.main()
