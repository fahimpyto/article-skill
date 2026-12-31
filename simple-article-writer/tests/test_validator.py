"""Automated checks for the Personage profile validator."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import validator  # noqa: E402  (path setup must run first)

GOOD_PATH = ROOT / "examples" / "good-example.md"
BAD_PATH = ROOT / "examples" / "bad-example.md"


def codes(report: validator.Report) -> set[str]:
    return {issue.code for issue in report.issues}


class ProfileValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.good = GOOD_PATH.read_text(encoding="utf-8")
        cls.bad = BAD_PATH.read_text(encoding="utf-8")

    # 1. Good example
    def test_good_example_passes_with_zero_errors_and_zero_warnings(self):
        report = validator.validate_text(self.good)
        self.assertEqual(report.errors, 0, [issue for issue in report.issues if issue.severity == "error"])
        self.assertEqual(report.warnings, 0, [issue for issue in report.issues if issue.severity == "warning"])
        self.assertTrue(report.passed)
        self.assertEqual(report.title, "Jhegson Mendez")
        self.assertEqual(report.paragraphs, 13)
        self.assertEqual(report.paragraph_word_counts[0], 47)
        self.assertEqual(report.faq_count, 9)
        self.assertEqual(report.table_count, 9)
        self.assertTrue(
            {"bio", "age", "physical", "relationship", "education", "career", "achievements", "social", "networth", "faq"}
            .issubset(report.section_roles)
        )

    # 2. Bad example
    def test_bad_example_fails_with_expected_violation_types(self):
        report = validator.validate_text(self.bad)
        found = codes(report)
        self.assertFalse(report.passed)
        self.assertEqual(report.faq_count, 2)
        self.assertEqual(report.table_count, 0)
        self.assertGreaterEqual(report.errors, 15)
        for required in (
            "metadata_missing",
            "intro_too_few",
            "missing_section",
            "table_malformed",
            "missing_table",
            "paragraph_word_count",
            "placeholder_text",
            "faq_too_few",
            "faq_missing_answer",
            "filler",
        ):
            self.assertIn(required, found)

    # 3. Metadata checks
    def test_metadata_fields_are_required_non_empty_and_dated(self):
        missing_net_worth = self.good.replace(
            "> **Net worth:** Approx. $3 million (estimated)  \n", ""
        )
        report = validator.validate_text(missing_net_worth)
        self.assertIn("metadata_missing", codes(report))
        self.assertTrue(any("Net worth" in issue.message for issue in report.issues if issue.code == "metadata_missing"))

        empty_born = self.good.replace("> **Born:** Apr 26, 1997  \n", "> **Born:**   \n")
        report = validator.validate_text(empty_born)
        self.assertIn("metadata_empty", codes(report))

        vague_date = self.good.replace("> **Updated:** Dec 30, 2026", "> **Updated:** Recently")
        report = validator.validate_text(vague_date)
        self.assertIn("metadata_date", codes(report))

    # 4. Required sections, heading variants, and FAQ requirement
    def test_faq_section_is_required(self):
        without_faq = self.good.split("## Common Questions About Jhegson Mendez")[0]
        report = validator.validate_text(without_faq)
        self.assertFalse(report.passed)
        self.assertEqual(report.faq_count, 0)
        missing = [issue for issue in report.issues if issue.code == "missing_section"]
        self.assertEqual(len(missing), 1)
        self.assertIn("Common Questions", missing[0].message)

    def test_heading_variants_map_to_profile_roles(self):
        cases = {
            "bio": ["Bakhar Nabieva Wiki", "Jhegson Mendez Short Bio", "Alex Morgan Quick Facts"],
            "age": ["Bakhar Nabieva Age and birth place", "How old is Jhegson Mendez?", "Age and Birthplace"],
            "physical": [
                "Bakhar Nabieva Height and Physical Information",
                "Jhegson Mendez Height and Physical Description",
            ],
            "relationship": [
                "Bakhar Nabieva Marital Status and Affairs",
                "Jhegson Mendez Relationship and Marital Status",
            ],
            "education": ["Educational Qualifications", "Jhegson Mendez Educational Backgrounds"],
            "career": ["Professional Life", "Jhegson Mendez's Professional Life and Controversy"],
            "achievements": ["Jhegson Mendez Career Achievements", "Career Highlights"],
            "social": ["Jhegson Mendez Social Media", "Instagram"],
            "networth": ["Bakhar Nabieva Net Worth and Salary", "Jhegson Mendez Net Worth and Salary Information"],
            "faq": ["Common Question of Bakhar Nabieva", "Common Questions About Jhegson Mendez", "FAQ"],
        }
        for role, headings in cases.items():
            for heading in headings:
                with self.subTest(role=role, heading=heading):
                    self.assertEqual(validator.classify_heading(heading), role)

    def test_faq_must_be_the_last_section(self):
        before_faq, faq_part = self.good.split("## Common Questions About Jhegson Mendez")
        before_net_worth, net_worth_part = before_faq.split(
            "## Jhegson Mendez Net Worth and Salary Information"
        )
        reordered = (
            before_net_worth
            + "## Common Questions About Jhegson Mendez"
            + faq_part
            + "## Jhegson Mendez Net Worth and Salary Information"
            + net_worth_part
        )
        report = validator.validate_text(reordered)
        self.assertIn("faq_not_last", codes(report))
        self.assertIn("section_order", codes(report))

    # 5. FAQ rules
    def test_faq_requires_minimum_questions_and_answers(self):
        marker = "## Common Questions About Jhegson Mendez"
        head, tail = self.good.split(marker)
        cut = tail.index("### Where was Jhegson Méndez born?")
        short_faq = head + marker + tail[:cut]
        report = validator.validate_text(short_faq)
        self.assertEqual(report.faq_count, 2)
        self.assertIn("faq_too_few", codes(report))

        no_question_mark = self.good.replace(
            "### Who is Jhegson Méndez?", "### Who is Jhegson Méndez", 1
        )
        self.assertIn("faq_question_format", codes(validator.validate_text(no_question_mark)))

        missing_answer = self.good.replace(
            "### Who is Jhegson Méndez?\n\n"
            "Ecuadorian defensive midfielder who joined Mamelodi Sundowns in December 2026 "
            "after returning to Independiente del Valle.\n\n"
            "### How old is Jhegson Méndez?",
            "### Who is Jhegson Méndez?\n\n### How old is Jhegson Méndez?",
        )
        self.assertNotEqual(missing_answer, self.good)
        self.assertIn("faq_missing_answer", codes(validator.validate_text(missing_answer)))

    # 6. Placeholder scanning
    def test_placeholder_copy_is_rejected_in_prose_and_tables(self):
        prose_placeholder = self.good.replace(
            "as a free agent in December 2026.\n\n|  |  |",
            "as a free agent in December 2026. This section will be updated soon.\n\n|  |  |",
        )
        report = validator.validate_text(prose_placeholder)
        self.assertIn("placeholder_text", codes(report))

        weak_cell = self.good.replace(
            "| **Marital Status** | Private; older profiles listed single |",
            "| **Marital Status** | Unknown |",
        )
        report = validator.validate_text(weak_cell)
        self.assertIn("placeholder_text", codes(report))
        self.assertTrue(any("Weak table value" in issue.message for issue in report.issues))

    # 7. Prose bounds and sentence checks
    def test_prose_paragraph_bounds_and_sentence_style_checks(self):
        short_intro = self.good.replace(
            "Jhegson Méndez is an Ecuadorian professional footballer who plays as a defensive midfielder "
            "for Mamelodi Sundowns in South Africa. He came through Independiente del Valle's academy "
            "and later played for Orlando City, Los Angeles FC, São Paulo and Elche. Sundowns officially "
            "unveiled him on 30 December 2026.",
            "Jhegson Méndez is a footballer.",
        )
        report = validator.validate_text(short_intro)
        self.assertIn("paragraph_word_count", codes(report))

        long_sentence = self.good.replace(
            "social media and estimated net worth.\n",
            "social media and estimated net worth. He has played football in Ecuador, the United States, "
            "Brazil, Spain and South Africa during a club career that has taken him from Mira to Quito, "
            "Orlando, Los Angeles, São Paulo, Elche and Pretoria over more than a decade as a professional.\n",
        )
        report = validator.validate_text(long_sentence)
        self.assertIn("sentence_too_long", codes(report))

        filler_and_repeat = self.good.replace(
            "social media and estimated net worth.\n",
            "social media and estimated net worth. This is very important. "
            "Jhegson Méndez was born on 26 April 1997 in Mira, Ecuador.\n",
        )
        report = validator.validate_text(filler_and_repeat)
        self.assertIn("filler", codes(report))
        self.assertIn("repeated_sentence", codes(report))

        no_punctuation = self.good.replace(
            "He keeps his parents and siblings out of the public eye. "
            "He moved from Independiente del Valle to Mamelodi Sundowns as a free agent in December 2026.",
            "He keeps his parents and siblings out of the public eye. "
            "He moved from Independiente del Valle to Mamelodi Sundowns as a free agent in December 2026",
        )
        self.assertNotEqual(no_punctuation, self.good)
        self.assertIn("missing_punctuation", codes(validator.validate_text(no_punctuation)))

    # 8. Table checks
    def test_table_structure_and_cell_checks(self):
        bad_separator = self.good.replace("| --- | --- |", "| --- |", 1)
        report = validator.validate_text(bad_separator)
        self.assertIn("table_malformed", codes(report))

        empty_cell = self.good.replace("| **Nickname** | Sebas |", "| **Nickname** |  |")
        report = validator.validate_text(empty_cell)
        self.assertIn("table_empty_cell", codes(report))

        thin_achievements = re.sub(
            r"\| \*\*(?:Ecuador Caps|Senior Goals|Major Tournaments|Transfer Fee History)\*\* \|[^\n]*\n",
            "",
            self.good,
        )
        self.assertNotEqual(thin_achievements, self.good)
        report = validator.validate_text(thin_achievements)
        self.assertIn("table_too_few_rows", codes(report))

    # 9. Net worth hedging
    def test_net_worth_section_requires_estimate_language(self):
        start = self.good.index("## Jhegson Mendez Net Worth and Salary Information")
        end = self.good.index("## Common Questions About Jhegson Mendez")
        replacement = (
            "## Jhegson Mendez Net Worth and Salary Information\n\n"
            "Jhegson Méndez has a fortune of $3 million in 2026. His contract with Mamelodi Sundowns "
            "pays a salary that remains private. He also earns money from football bonuses and commercial work. "
            "The total reflects his playing career in Ecuador, the United States, Brazil and Spain.\n\n"
            "|  |  |\n"
            "| --- | --- |\n"
            "| **Total** | $3 million |\n"
            "| **Contract** | Private |\n"
            "| **Source** | Public profiles |\n\n"
        )
        mutated = self.good[:start] + replacement + self.good[end:]
        report = validator.validate_text(mutated)
        self.assertEqual(report.errors, 0, [issue for issue in report.issues if issue.severity == "error"])
        self.assertIn("net_worth_unhedged", codes(report))

    # 10. Images, optional captions, and allow-warnings
    def test_images_captions_and_warning_opt_in(self):
        image = (
            "![Jhegson Méndez in action for Orlando City](https://example.com/jhegson-mendez.jpg)\n"
            "*Jhegson Méndez in action for Orlando City*\n\n"
        )
        with_image = self.good.replace(
            "## Jhegson Mendez Short Bio\n\n",
            "## Jhegson Mendez Short Bio\n\n" + image,
            1,
        )
        report = validator.validate_text(with_image)
        self.assertEqual((report.errors, report.warnings), (0, 0), report.issues)
        self.assertTrue(report.passed)

        no_alt = with_image.replace(
            "![Jhegson Méndez in action for Orlando City]",
            "![]",
            1,
        )
        report = validator.validate_text(no_alt)
        self.assertEqual(report.errors, 0)
        self.assertIn("image_missing_alt", codes(report))
        self.assertFalse(report.passed)
        self.assertTrue(validator.validate_text(no_alt, allow_warnings=True).passed)

    # 11. Markdown comments, front matter, and code fences are ignored
    def test_non_article_markdown_is_ignored(self):
        text = (
            "---\n"
            "title: Draft with TBD and will update soon\n"
            "---\n\n"
            "<!-- hidden note: will update soon; TBD; Unknown -->\n\n"
            + self.good
            + "\n\n```text\nwill update soon; TBD\n```\n"
        )
        report = validator.validate_text(text)
        self.assertEqual((report.errors, report.warnings), (0, 0), report.issues)
        self.assertEqual(report.title, "Jhegson Mendez")

    # 12. Title check
    def test_h1_title_is_required(self):
        no_title = self.good.replace("# Jhegson Mendez\n\n", "", 1)
        report = validator.validate_text(no_title)
        self.assertIn("missing_title", codes(report))

    # 13. CLI behavior and JSON output
    def test_cli_exit_codes_and_json_report(self):
        good = subprocess.run(
            [sys.executable, str(SCRIPTS / "validator.py"), str(GOOD_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertIn("PASS: Jhegson Mendez", good.stdout)
        self.assertIn("9 FAQ item(s)", good.stdout)
        self.assertIn("Result: PASS (0 errors, 0 warnings)", good.stdout)

        bad = subprocess.run(
            [sys.executable, str(SCRIPTS / "validator.py"), str(BAD_PATH), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(bad.returncode, 1, bad.stderr)
        payload = json.loads(bad.stdout)
        self.assertFalse(payload["passed"])
        self.assertEqual(payload["title"], "Bakhar Nabieva")
        self.assertEqual(payload["faq_count"], 2)
        self.assertEqual(payload["table_count"], 0)
        self.assertGreater(payload["errors"], 0)


if __name__ == "__main__":
    unittest.main()
