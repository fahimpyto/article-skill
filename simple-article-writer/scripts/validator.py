#!/usr/bin/env python3
"""Validate the simple-article-writer style contract.

The validator checks the article body (prose paragraphs) and ignores Markdown
headings, lists, tables, images, code blocks, HTML comments, and front matter.

Hard errors:
  * body paragraph outside the allowed word count (45-60 by default)
  * semicolon in a sentence
  * coordinating conjunction (and, but, or, so, yet, for, nor) in a sentence
  * subordinating word (because, although, while, ...) in a sentence
  * more than one comma in a sentence
  * an obvious participial phrase
  * a sentence without final punctuation

Warnings (also fail the default CLI check because the workflow requires 0/0):
  * sentence longer than 18 words or shorter than 3 words
  * likely hard word (12+ letters or 4+ estimated syllables)
  * filler word or phrase
  * three or more modifier-like words in a row
  * exact repeated sentence

This is a conservative guardrail, not a full grammar parser. The writer still
reviews meaning, facts, and one-main-idea-per-sentence discipline.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence

__version__ = "1.0.0"

DEFAULT_MIN_WORDS = 45
DEFAULT_MAX_WORDS = 60
DEFAULT_MAX_SENTENCE_WORDS = 18

# Required word lists from the skill contract. The body scanner is deliberately
# conservative and flags these words wherever they appear in the article body.
COORDINATORS = ("and", "but", "or", "so", "yet", "for", "nor")
SUBORDINATORS = (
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
)
COORDINATOR_SET = frozenset(COORDINATORS)
SUBORDINATOR_SET = frozenset(SUBORDINATORS)

FILLER_WORDS = frozenset(
    {"actually", "basically", "just", "literally", "quite", "rather", "really", "simply", "truly", "very"}
)
FILLER_PHRASES = (
    "in fact",
    "of course",
    "needless to say",
    "it is important to note",
    "it is worth noting",
    "in many ways",
    "at the end of the day",
)

ABBREVIATIONS = (
    "Dr",
    "Mr",
    "Mrs",
    "Ms",
    "Prof",
    "Sr",
    "Jr",
    "St",
    "vs",
    "etc",
    "e.g",
    "i.e",
    "U.S",
    "U.K",
)
FINITE_MARKERS = frozenset(
    {
        "am",
        "is",
        "are",
        "was",
        "were",
        "be",
        "been",
        "being",
        "has",
        "have",
        "had",
        "do",
        "does",
        "did",
        "can",
        "could",
        "will",
        "would",
        "shall",
        "should",
        "may",
        "might",
        "must",
        "makes",
        "made",
        "means",
        "seems",
        "becomes",
        "remains",
    }
)
MODIFIER_SUFFIXES = ("able", "al", "ary", "est", "ful", "ible", "ic", "ish", "ive", "less", "ly", "ory", "ous")
IRREGULAR_PARTICIPLES = frozenset(
    {
        "been", "begun", "born", "bought", "brought", "built", "caught", "chosen", "done", "drawn",
        "driven", "eaten", "fallen", "found", "frozen", "given", "gone", "grown", "held", "hidden",
        "kept", "known", "left", "lost", "made", "paid", "said", "seen", "sent", "shown", "sold",
        "spoken", "stolen", "taken", "taught", "thought", "told", "torn", "worn", "written",
    }
)
# Words ending in -ed or -ing that are normally not participles in running text.
NON_PARTICIPLE_WORDS = frozenset(
    {
        "bed", "fed", "led", "red", "wed", "need", "seed", "feed", "speed", "breed", "greed", "deed",
        "reed", "weed", "king", "ring", "sing", "wing", "thing", "nothing", "something", "anything",
        "everything", "morning", "evening", "bring", "string", "spring",
    }
)

WORD_RE = re.compile(r"[^\W_]+(?:['\u2019\-][^\W_]+)*", re.UNICODE)
SENTENCE_END_RE = re.compile(r"[.!?]+[\"')\]]*(?=\s|$)")
LIST_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
HEADING_RE = re.compile(r"^#{1,6}(?:\s+|$)")
RULE_RE = re.compile(r"^(?:[-*_]\s*){3,}$")
FENCE_RE = re.compile(r"^(```|~~~)")
URL_RE = re.compile(r"https?://[^\s<>]+")
COMMA_IN_NUMBER_RE = re.compile(r"(?<=\d),(?=\d{3}\b)")


@dataclass
class Issue:
    severity: str
    code: str
    message: str
    line: int
    paragraph: int
    sentence: int | None = None
    excerpt: str = ""


@dataclass
class Report:
    passed: bool
    paragraphs: int
    sentences: int
    words: int
    errors: int
    warnings: int
    paragraph_word_counts: list[int]
    paragraph_lines: list[int]
    min_words: int
    max_words: int
    max_sentence_words: int
    issues: list[Issue]

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class _Paragraph:
    number: int
    text: str
    start_line: int
    end_line: int
    spans: list[tuple[int, int, int]]  # (start offset, end offset, line number)

    def line_at(self, offset: int) -> int:
        for start, end, line_number in self.spans:
            if start <= offset < end:
                return line_number
        return self.start_line


def words_in(text: str) -> list[str]:
    """Return countable words, keeping contractions and hyphenated words whole."""
    return WORD_RE.findall(text)


def clean_inline(text: str) -> str:
    """Turn one line of Markdown prose into plain text for checking."""
    text = re.sub(r"<!--.*?-->", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = URL_RE.sub(" ", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("**", "").replace("__", "")
    text = re.sub(r"(?<!\w)[*_]([^*_]+)[*_](?!\w)", r"\1", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _strip_front_matter(lines: list[str]) -> int:
    """Return the first content index, skipping a leading YAML front matter block."""
    if not lines or lines[0].lstrip("\ufeff").strip() != "---":
        return 0
    for index in range(1, len(lines)):
        if lines[index].strip() in {"---", "..."}:
            return index + 1
    return 0


def extract_paragraphs(text: str) -> list[_Paragraph]:
    """Extract body paragraphs with source line mapping."""
    lines = text.splitlines()
    start_index = _strip_front_matter(lines)

    paragraphs: list[_Paragraph] = []
    buffer: list[tuple[int, str]] = []
    in_fence = False
    in_comment = False

    def flush() -> None:
        nonlocal buffer
        if not buffer:
            return
        parts: list[str] = []
        spans: list[tuple[int, int, int]] = []
        offset = 0
        for line_number, cleaned in buffer:
            if parts:
                offset += 1  # the single space used to join wrapped lines
            start = offset
            parts.append(cleaned)
            offset += len(cleaned)
            spans.append((start, offset, line_number))
        joined = " ".join(parts).strip()
        if joined:
            paragraphs.append(
                _Paragraph(
                    number=len(paragraphs) + 1,
                    text=joined,
                    start_line=buffer[0][0],
                    end_line=buffer[-1][0],
                    spans=spans,
                )
            )
        buffer = []

    for index in range(start_index, len(lines)):
        line_number = index + 1
        raw = lines[index].rstrip()
        stripped = raw.strip()

        if FENCE_RE.match(stripped):
            flush()
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if in_comment:
            if "-->" in stripped:
                in_comment = False
            flush()
            continue

        if not stripped:
            flush()
            continue

        if stripped.startswith("<!--"):
            flush()
            if "-->" not in stripped:
                in_comment = True
            continue

        if HEADING_RE.match(stripped) or RULE_RE.match(stripped) or stripped.startswith("|"):
            flush()
            continue

        if LIST_RE.match(stripped):
            flush()
            continue

        content = stripped
        while content.startswith(">"):
            content = content[1:].lstrip()
        if not content:
            flush()
            continue

        cleaned = clean_inline(content)
        if not cleaned:
            flush()
            continue

        buffer.append((line_number, cleaned))

    flush()
    return paragraphs


def _mask_periods(text: str) -> str:
    """Hide periods that do not end sentences while preserving string length."""
    masked = re.sub(r"(?<=\d)\.(?=\d)", "\x01", text)
    for abbreviation in ABBREVIATIONS:
        pattern = re.compile(rf"(?<!\w){re.escape(abbreviation)}\.", re.IGNORECASE)
        masked = pattern.sub(lambda match: match.group(0)[:-1] + "\x01", masked)
    masked = re.sub(r"\b([A-Z])\.", lambda match: match.group(1) + "\x01", masked)
    return masked


def split_sentences(paragraph: str) -> list[tuple[int, str]]:
    """Split a paragraph into (start offset, sentence text) pairs."""
    masked = _mask_periods(paragraph)
    sentences: list[tuple[int, str]] = []
    start = 0

    def add(start_offset: int, end_offset: int) -> None:
        chunk = paragraph[start_offset:end_offset]
        if chunk.strip():
            leading = len(chunk) - len(chunk.lstrip())
            sentences.append((start_offset + leading, chunk.strip()))

    for match in SENTENCE_END_RE.finditer(masked):
        add(start, match.end())
        start = match.end()
    if start < len(paragraph):
        add(start, len(paragraph))
    return sentences


def estimate_syllables(word: str) -> int:
    """Small, dependency-free syllable estimate for vocabulary warnings."""
    cleaned = re.sub(r"[^a-z]", "", word.lower())
    if not cleaned:
        return 0
    if len(cleaned) <= 3:
        return 1
    cleaned = re.sub(r"(?:[^laeiouy]e|[^laeiouy]es|ed)$", "", cleaned)
    groups = re.findall(r"[aeiouy]+", cleaned)
    return max(1, len(groups))


def is_modifier_like(word: str) -> bool:
    lower = word.lower()
    return len(lower) > 4 and lower.endswith(MODIFIER_SUFFIXES)


def _looks_participial(word: str) -> bool:
    """Return True for words that look like -ing/-ed participles."""
    if word in IRREGULAR_PARTICIPLES:
        return True
    if word in NON_PARTICIPLE_WORDS:
        return False
    if word.endswith("ing") and len(word) >= 5:
        return True
    return word.endswith("ed") and len(word) >= 4


def _participial_reason(sentence: str, tokens: Sequence[str]) -> str | None:
    """Detect clear -ing/-ed participial patterns without a full parser."""
    if not tokens:
        return None
    lower_sentence = sentence.lower()
    first = tokens[0].lower()

    if first in {"being", "having"}:
        return "Sentence starts with a participial word. Rewrite it as a full simple sentence."

    if _looks_participial(first) and "," in sentence:
        first_comma = sentence.index(",")
        # Treat an early comma as introductory unless a finite verb appears
        # before it. This keeps gerund subjects such as "Reading is fun, too."
        # from being flagged as a participial phrase.
        before_comma = sentence[:first_comma]
        before_tokens = [token.lower() for token in words_in(before_comma)]
        if len(before_tokens) <= 8 and not any(token in FINITE_MARKERS for token in before_tokens[1:]):
            return "Sentence may open with a participial phrase. Turn it into its own simple sentence."

    for match in re.finditer(r",\s*([a-z]+)\b", lower_sentence):
        if _looks_participial(match.group(1)):
            return "Sentence may contain a participial phrase after a comma. Split the idea into a new sentence."

    return None


def _short_excerpt(sentence: str, limit: int = 170) -> str:
    sentence = re.sub(r"\s+", " ", sentence).strip()
    if len(sentence) <= limit:
        return sentence
    return sentence[: limit - 3].rstrip() + "..."


def validate_text(
    text: str,
    *,
    min_words: int = DEFAULT_MIN_WORDS,
    max_words: int = DEFAULT_MAX_WORDS,
    max_sentence_words: int = DEFAULT_MAX_SENTENCE_WORDS,
    allow_terms: Iterable[str] = (),
    allow_warnings: bool = False,
) -> Report:
    """Validate article text and return a structured report.

    ``allow_terms`` exempts technical terms from hard-word warnings only. It
    never exempts coordinators, subordinators, commas, or semicolons.
    """
    if min_words < 1 or max_words < min_words or max_sentence_words < 1:
        raise ValueError("Word limits must be positive, and max_words must be at least min_words.")

    allowed_terms = {term.lower() for term in allow_terms}
    paragraphs = extract_paragraphs(text)
    issues: list[Issue] = []
    paragraph_word_counts: list[int] = []
    paragraph_lines: list[int] = []
    seen_sentences: dict[str, tuple[int, int]] = {}
    total_sentences = 0
    total_words = 0

    if not paragraphs:
        issues.append(
            Issue(
                severity="error",
                code="no_paragraphs",
                message="No body paragraphs found. Add at least one prose paragraph.",
                line=1,
                paragraph=0,
            )
        )

    for paragraph in paragraphs:
        paragraph_words = words_in(paragraph.text)
        word_count = len(paragraph_words)
        paragraph_word_counts.append(word_count)
        paragraph_lines.append(paragraph.start_line)
        total_words += word_count

        if word_count < min_words:
            issues.append(
                Issue(
                    severity="error",
                    code="paragraph_word_count",
                    message=f"Paragraph has {word_count} words. Target is {min_words}-{max_words} words (too short).",
                    line=paragraph.start_line,
                    paragraph=paragraph.number,
                    excerpt=_short_excerpt(paragraph.text),
                )
            )
        elif word_count > max_words:
            issues.append(
                Issue(
                    severity="error",
                    code="paragraph_word_count",
                    message=f"Paragraph has {word_count} words. Target is {min_words}-{max_words} words (too long).",
                    line=paragraph.start_line,
                    paragraph=paragraph.number,
                    excerpt=_short_excerpt(paragraph.text),
                )
            )

        for sentence_number, (offset, sentence) in enumerate(split_sentences(paragraph.text), start=1):
            total_sentences += 1
            line_number = paragraph.line_at(offset)
            tokens = words_in(sentence)
            lower_tokens = [token.lower() for token in tokens]
            excerpt = _short_excerpt(sentence)

            def add(severity: str, code: str, message: str) -> None:
                issues.append(
                    Issue(
                        severity=severity,
                        code=code,
                        message=message,
                        line=line_number,
                        paragraph=paragraph.number,
                        sentence=sentence_number,
                        excerpt=excerpt,
                    )
                )

            if not re.search(r"[.!?][\"')\]]*$", sentence):
                add("error", "missing_punctuation", "Sentence has no final punctuation.")

            if ";" in sentence:
                add("error", "semicolon", "Semicolon found. Split the sentence into separate simple sentences.")

            coordinator_hits = []
            for token in lower_tokens:
                if token in COORDINATOR_SET and token not in coordinator_hits:
                    coordinator_hits.append(token)
            for token in coordinator_hits:
                add(
                    "error",
                    "compound_conjunction",
                    f"Coordinating conjunction '{token}' found. Do not join clauses with '{token}'. "
                    "Split the idea into separate simple sentences.",
                )

            subordinator_hits = []
            for token in lower_tokens:
                if token in SUBORDINATOR_SET and token not in subordinator_hits:
                    subordinator_hits.append(token)
            for token in subordinator_hits:
                add(
                    "error",
                    "subordinator",
                    f"Subordinating word '{token}' found. It creates a complex sentence. "
                    "Split the idea into separate simple sentences.",
                )

            comma_count = len(re.findall(r",", COMMA_IN_NUMBER_RE.sub("", sentence)))
            if comma_count > 1:
                add(
                    "error",
                    "multiple_commas",
                    f"Sentence has {comma_count} commas. Use at most one comma per sentence.",
                )

            participial = _participial_reason(sentence, tokens)
            if participial:
                add("error", "participial_phrase", participial)

            if len(tokens) > max_sentence_words:
                add(
                    "warning",
                    "sentence_too_long",
                    f"Sentence has {len(tokens)} words. Aim for 6-14 words and stay at {max_sentence_words} or fewer.",
                )
            if 0 < len(tokens) < 3:
                add("warning", "sentence_too_short", "Sentence is very short. Check that it is not a fragment.")

            modifier_run = 0
            longest_run = 0
            for token in tokens:
                if is_modifier_like(token):
                    modifier_run += 1
                    longest_run = max(longest_run, modifier_run)
                else:
                    modifier_run = 0
            if longest_run >= 3:
                add(
                    "warning",
                    "stacked_modifiers",
                    "Three or more modifier-like words appear in a row. Use one clear modifier.",
                )

            lower_sentence = sentence.lower()
            for phrase in FILLER_PHRASES:
                if re.search(rf"\b{re.escape(phrase)}\b", lower_sentence):
                    add("warning", "filler", f"Filler phrase found: '{phrase}'. Cut it or replace it with a real fact.")
            filler_words = []
            for token in lower_tokens:
                if token in FILLER_WORDS and token not in filler_words:
                    filler_words.append(token)
            for token in filler_words:
                add("warning", "filler", f"Possible filler word found: '{token}'. Remove it if it adds no meaning.")

            hard_words = []
            for token in tokens:
                lower = token.lower()
                if lower in allowed_terms or not token.replace("-", "").isalpha():
                    continue
                if token[:1].isupper():
                    continue  # proper names and sentence-initial words are exempt
                if len(lower) >= 12 or estimate_syllables(lower) >= 4:
                    hard_words.append(token)
            if hard_words:
                add(
                    "warning",
                    "hard_word",
                    "Check hard word choice: "
                    + ", ".join(sorted(set(hard_words)))
                    + ". Prefer a shorter everyday word or allow the term explicitly.",
                )

            normalized = re.sub(r"[^a-z0-9]+", " ", lower_sentence).strip()
            if normalized:
                if normalized in seen_sentences:
                    first_paragraph, first_sentence = seen_sentences[normalized]
                    add(
                        "warning",
                        "repeated_sentence",
                        f"Sentence repeats paragraph {first_paragraph}, sentence {first_sentence}. Cut the padding.",
                    )
                else:
                    seen_sentences[normalized] = (paragraph.number, sentence_number)

    errors = sum(1 for issue in issues if issue.severity == "error")
    warnings = sum(1 for issue in issues if issue.severity == "warning")
    passed = errors == 0 and (allow_warnings or warnings == 0)
    return Report(
        passed=passed,
        paragraphs=len(paragraphs),
        sentences=total_sentences,
        words=total_words,
        errors=errors,
        warnings=warnings,
        paragraph_word_counts=paragraph_word_counts,
        paragraph_lines=paragraph_lines,
        min_words=min_words,
        max_words=max_words,
        max_sentence_words=max_sentence_words,
        issues=issues,
    )


def _format_issue(issue: Issue) -> list[str]:
    location = f"line {issue.line}"
    if issue.paragraph:
        location += f", paragraph {issue.paragraph}"
    if issue.sentence is not None:
        location += f", sentence {issue.sentence}"
    lines = [f"  - {location} [{issue.code}]: {issue.message}"]
    if issue.excerpt:
        lines.append(f"      > {issue.excerpt}")
    return lines


def format_report(report: Report) -> str:
    status = "PASS" if report.passed else "FAIL"
    lines = [
        f"{status}: {report.paragraphs} body paragraph(s), {report.sentences} sentence(s), {report.words} word(s)",
        f"Paragraph word counts (target {report.min_words}-{report.max_words}):",
    ]
    if not report.paragraph_word_counts:
        lines.append("  (no body paragraphs found)")
    for number, (count, line_number) in enumerate(
        zip(report.paragraph_word_counts, report.paragraph_lines), start=1
    ):
        if count < report.min_words:
            state = "TOO SHORT"
        elif count > report.max_words:
            state = "TOO LONG"
        else:
            state = "OK"
        lines.append(f"  Paragraph {number} (line {line_number}): {count} words [{state}]")

    errors = [issue for issue in report.issues if issue.severity == "error"]
    warnings = [issue for issue in report.issues if issue.severity == "warning"]

    lines.append(f"Errors ({len(errors)}):")
    if errors:
        for issue in errors:
            lines.extend(_format_issue(issue))
    else:
        lines.append("  none")

    lines.append(f"Warnings ({len(warnings)}):")
    if warnings:
        for issue in warnings:
            lines.extend(_format_issue(issue))
    else:
        lines.append("  none")

    lines.append(f"Result: {status} ({report.errors} errors, {report.warnings} warnings)")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validator.py",
        description="Validate simple-article-writer paragraphs and sentences.",
    )
    parser.add_argument("file", help="Markdown or text draft to check. Use - for standard input.")
    parser.add_argument("--min-words", type=int, default=DEFAULT_MIN_WORDS, help="Minimum words per body paragraph (default: 45).")
    parser.add_argument("--max-words", type=int, default=DEFAULT_MAX_WORDS, help="Maximum words per body paragraph (default: 60).")
    parser.add_argument(
        "--max-sentence-words",
        type=int,
        default=DEFAULT_MAX_SENTENCE_WORDS,
        help="Soft maximum words per sentence (default: 18).",
    )
    parser.add_argument(
        "--allow-term",
        action="append",
        default=[],
        metavar="WORD",
        help="Exempt a technical term from hard-word warnings. Repeat as needed.",
    )
    parser.add_argument(
        "--allow-warnings",
        action="store_true",
        help="Exit 0 when only warnings remain. Default requires 0 errors and 0 warnings.",
    )
    parser.add_argument("--json", action="store_true", help="Print the report as JSON.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.min_words < 1 or args.max_words < args.min_words or args.max_sentence_words < 1:
        parser.error("Word limits must be positive, and --max-words must be at least --min-words.")

    try:
        if args.file == "-":
            text = sys.stdin.read()
        else:
            text = Path(args.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: cannot read input: {exc}", file=sys.stderr)
        return 2

    report = validate_text(
        text,
        min_words=args.min_words,
        max_words=args.max_words,
        max_sentence_words=args.max_sentence_words,
        allow_terms=args.allow_term,
        allow_warnings=args.allow_warnings,
    )

    if args.json:
        print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(format_report(report))
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
