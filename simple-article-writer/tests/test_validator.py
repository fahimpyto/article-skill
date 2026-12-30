"""Automated checks for the simple-article-writer validator."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import validator  # noqa: E402  (path setup must run first)


FIVE_WORD_SENTENCES = [
    "Maya reads one good book.",
    "Liam draws a red boat.",
    "Nora feeds the small cat.",
    "Omar opens the blue box.",
    "Rita writes a short note.",
    "Paul cleans the large room.",
    "Sara cooks a warm meal.",
    "Tariq rides a fast bike.",
    "Lena sings a soft song.",
    "Ben builds a small desk.",
    "Ava paints a bright star.",
    "Ravi plants a green tree.",
]


def make_paragraph(sentence_count: int) -> str:
    return " ".join(FIVE_WORD_SENTENCES[:sentence_count])


def only_short_check(text: str) -> validator.Report:
    """Validate with a one-word paragraph minimum to isolate sentence checks."""
    return validator.validate_text(text, min_words=1, max_words=60)


class ValidatorTests(unittest.TestCase):
    # 1. Good example
    def test_good_example_passes_with_zero_errors_and_zero_warnings(self):
        text = (ROOT / "examples" / "good-example.md").read_text(encoding="utf-8")
        report = validator.validate_text(text)
        self.assertEqual(report.errors, 0, [issue for issue in report.issues if issue.severity == "error"])
        self.assertEqual(report.warnings, 0, [issue for issue in report.issues if issue.severity == "warning"])
        self.assertTrue(report.passed)
        self.assertEqual(report.paragraphs, 2)
        self.assertEqual(report.paragraph_word_counts, [52, 52])

    # 2. Bad example
    def test_bad_example_fails_with_all_required_violation_types(self):
        text = (ROOT / "examples" / "bad-example.md").read_text(encoding="utf-8")
        report = validator.validate_text(text)
        codes = {issue.code for issue in report.issues}
        self.assertFalse(report.passed)
        self.assertEqual(report.paragraph_word_counts, [29, 76])
        for required in (
            "paragraph_word_count",
            "semicolon",
            "compound_conjunction",
            "subordinator",
            "multiple_commas",
            "participial_phrase",
        ):
            self.assertIn(required, codes)
        self.assertGreaterEqual(report.errors, 6)

    # 3. Compound sentence detection
    def test_compound_sentence_conjunctions_are_detected(self):
        cases = [
            "She opened the door and she walked inside.",
            "He wanted tea but the shop was closed.",
            "We can walk or we can take the bus.",
            "The rain stopped so we went outside.",
            "She trained hard yet she lost the race.",
            "He stayed home for he felt ill.",
            "She did not sing nor did she dance.",
        ]
        for sentence in cases:
            with self.subTest(sentence=sentence):
                report = only_short_check(sentence)
                codes = [issue.code for issue in report.issues]
                self.assertIn("compound_conjunction", codes)
                self.assertFalse(report.passed)
        for word in validator.COORDINATORS:
            self.assertIn(word, validator.COORDINATOR_SET)

    # 4. Complex / subordinate clause detection
    def test_subordinate_clauses_and_subordinators_are_detected(self):
        cases = [
            "She stayed inside because the rain was heavy.",
            "Although she was tired, she finished the report.",
        ]
        for sentence in cases:
            with self.subTest(sentence=sentence):
                report = only_short_check(sentence)
                codes = [issue.code for issue in report.issues]
                self.assertIn("subordinator", codes)
                self.assertFalse(report.passed)

        required = {
            "because",
            "although",
            "while",
            "since",
            "if",
            "when",
            "which",
            "that",
            "who",
            "where",
            "after",
            "before",
            "as",
            "whereas",
            "despite",
            "though",
        }
        self.assertEqual(validator.SUBORDINATOR_SET, required)
        sample = " ".join(f"She said {word} now." for word in sorted(required))
        report = validator.validate_text(sample, min_words=1, max_words=1000)
        self.assertEqual(report.errors, len(required))

    # 5. Semicolon detection
    def test_semicolons_are_detected(self):
        report = only_short_check("Maya opened the door; the room was empty.")
        codes = [issue.code for issue in report.issues]
        self.assertIn("semicolon", codes)
        self.assertEqual(report.errors, 1)
        self.assertFalse(report.passed)

    # 6. Multiple comma detection
    def test_multiple_commas_are_detected_but_one_comma_is_allowed(self):
        bad = only_short_check("Maya packed apples, bread, cheese, water.")
        self.assertIn("multiple_commas", [issue.code for issue in bad.issues])
        self.assertFalse(bad.passed)

        good = only_short_check("At noon, Maya walked home.")
        self.assertEqual(good.errors, 0, good.issues)
        self.assertTrue(good.passed)

    # 7. Paragraph word count bounds
    def test_paragraph_word_count_bounds_are_inclusive_45_to_60(self):
        short_44 = make_paragraph(8) + " Maya reads good books."
        self.assertEqual(len(validator.words_in(short_44)), 44)
        report = validator.validate_text(short_44)
        self.assertIn("paragraph_word_count", [issue.code for issue in report.issues])
        self.assertFalse(report.passed)

        at_45 = make_paragraph(9)
        self.assertEqual(len(validator.words_in(at_45)), 45)
        report = validator.validate_text(at_45)
        self.assertEqual((report.errors, report.warnings), (0, 0), report.issues)
        self.assertTrue(report.passed)

        at_60 = make_paragraph(12)
        self.assertEqual(len(validator.words_in(at_60)), 60)
        report = validator.validate_text(at_60)
        self.assertEqual((report.errors, report.warnings), (0, 0), report.issues)
        self.assertTrue(report.passed)

        long_61 = " ".join(FIVE_WORD_SENTENCES[:11] + ["Ravi plants a green tree today."])
        self.assertEqual(len(validator.words_in(long_61)), 61)
        report = validator.validate_text(long_61)
        self.assertIn("paragraph_word_count", [issue.code for issue in report.issues])
        self.assertFalse(report.passed)

    # Extra coverage: participial phrases are errors
    def test_participial_phrases_are_detected(self):
        cases = [
            "Walking to work, Maya called her sister.",
            "The report, written in a hurry, had a small mistake.",
        ]
        for sentence in cases:
            with self.subTest(sentence=sentence):
                report = only_short_check(sentence)
                self.assertIn("participial_phrase", [issue.code for issue in report.issues])
                self.assertFalse(report.passed)

    # Extra coverage: Markdown structure and exact line reporting
    def test_markdown_structure_is_ignored_and_source_lines_are_reported(self):
        text = (
            "---\n"
            "title: Draft\n"
            "---\n\n"
            "# Heading with and because\n\n"
            "<!-- hidden note with because; and, and, and -->\n\n"
            "## Section\n\n"
            "Maya opened the door and she walked inside.\n\n"
            "- A list item with because\n"
            "| table | cell |\n"
            "```\n"
            "code with because\n"
            "```\n"
        )
        report = validator.validate_text(text, min_words=1, max_words=60)
        self.assertEqual(report.paragraphs, 1)
        self.assertEqual(report.paragraph_lines, [11])
        error = next(issue for issue in report.issues if issue.severity == "error")
        self.assertEqual(error.line, 11)
        self.assertEqual(error.paragraph, 1)
        self.assertEqual(error.sentence, 1)
        self.assertEqual(error.code, "compound_conjunction")

    # Extra coverage: CLI behavior and JSON output
    def test_cli_exit_codes_and_json_report(self):
        good = subprocess.run(
            [sys.executable, str(SCRIPTS / "validator.py"), str(ROOT / "examples" / "good-example.md")],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertIn("PASS", good.stdout)
        self.assertIn("Paragraph 1 (line 3): 52 words [OK]", good.stdout)
        self.assertIn("Paragraph 2 (line 5): 52 words [OK]", good.stdout)
        self.assertIn("Result: PASS (0 errors, 0 warnings)", good.stdout)

        bad = subprocess.run(
            [sys.executable, str(SCRIPTS / "validator.py"), str(ROOT / "examples" / "bad-example.md"), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(bad.returncode, 1, bad.stderr)
        payload = json.loads(bad.stdout)
        self.assertFalse(payload["passed"])
        self.assertEqual(payload["paragraph_word_counts"], [29, 76])
        self.assertGreater(payload["errors"], 0)


if __name__ == "__main__":
    unittest.main()
