#!/usr/bin/env python3
"""Validate Personage-style biography and net-worth profile articles.

The validator checks a Markdown profile article for the editorial format used
by the skill:

  * one H1 title
  * a metadata header with From the desk, Born, Age, Net worth and Updated
  * at least two intro paragraphs
  * required H2 sections: Short Bio / Wiki, Age, Height / Physical,
    Relationship / Marital, Education, Professional Life / Career,
    Net Worth / Salary and Common Questions (FAQ)
  * at least one two-column quick-fact table in every data section
  * a FAQ with at least five H3 questions, each followed by a short answer
  * clean, placeholder-free copy

Errors and warnings are both reported. By default the validator passes only
at 0 errors and 0 warnings. It is a deterministic guardrail, not a fact checker
or a full grammar parser. The writer still verifies every fact and reads the
article for accuracy, tone and privacy.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Sequence

__version__ = "2.0.0"

DEFAULT_MIN_WORDS = 25
DEFAULT_MAX_WORDS = 90
DEFAULT_MAX_SENTENCE_WORDS = 38
DEFAULT_MIN_FAQ = 5
TARGET_WORDS = "45-70"

REQUIRED_METADATA = (
    ("desk", "From the desk"),
    ("born", "Born"),
    ("age", "Age"),
    ("net_worth", "Net worth"),
    ("updated", "Updated"),
)
REQUIRED_ROLES = (
    "bio",
    "age",
    "physical",
    "relationship",
    "education",
    "career",
    "networth",
    "faq",
)
OPTIONAL_ROLES = ("achievements", "social")
CORE_ORDER = (
    "bio",
    "age",
    "physical",
    "relationship",
    "education",
    "career",
    "networth",
    "faq",
)
ROLE_LABELS = {
    "bio": "Short Bio / Wiki",
    "age": "Age and Birthplace",
    "physical": "Height and Physical Description",
    "relationship": "Relationship and Marital Status",
    "education": "Educational Background",
    "career": "Professional Life and Career",
    "achievements": "Career Achievements",
    "social": "Social Media",
    "networth": "Net Worth and Salary",
    "faq": "Common Questions (FAQ)",
}

ROLE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("faq", re.compile(r"\b(?:common questions?|frequently asked questions?|faq)\b", re.IGNORECASE)),
    ("networth", re.compile(r"\b(?:net worth|networth|salary|salaries|earnings|income)\b", re.IGNORECASE)),
    (
        "achievements",
        re.compile(
            r"\b(?:achievements?|honou?rs?|awards?|career highlights|accomplishments?|trophies)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "social",
        re.compile(r"\b(?:social media|instagram|online presence|followers|social accounts?)\b", re.IGNORECASE),
    ),
    (
        "education",
        re.compile(r"\b(?:education|educational|qualifications?|schooling|academic|academy)\b", re.IGNORECASE),
    ),
    (
        "relationship",
        re.compile(r"\b(?:relationship|relationships|marital|dating|affairs?|personal life)\b", re.IGNORECASE),
    ),
    (
        "physical",
        re.compile(r"\b(?:height|heights|physical|body measurements|measurements|body stats)\b", re.IGNORECASE),
    ),
    ("age", re.compile(r"\b(?:how old|age|birthplace|birth place|born)\b", re.IGNORECASE)),
    ("bio", re.compile(r"\b(?:short bio|bio|wiki|biography|quick facts|profile)\b", re.IGNORECASE)),
    (
        "career",
        re.compile(
            r"\b(?:professional life|professional career|club career|playing career|business career|"
            r"career timeline|main career|career)\b",
            re.IGNORECASE,
        ),
    ),
)

METADATA_LABEL_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("desk", re.compile(r"from the desk", re.IGNORECASE)),
    ("born", re.compile(r"\bborn\b", re.IGNORECASE)),
    ("age", re.compile(r"\bage\b", re.IGNORECASE)),
    ("net_worth", re.compile(r"\bnet worth\b", re.IGNORECASE)),
    ("updated", re.compile(r"\bupdated\b", re.IGNORECASE)),
)

MONTHS = (
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|"
    r"aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
)
UPDATED_DATE_RE = re.compile(
    rf"(?:\b{MONTHS}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+\d{{4}}\b|"
    rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+{MONTHS}\.?,?\s+\d{{4}}\b|"
    rf"\b\d{{4}}-\d{{2}}-\d{{2}}\b)",
    re.IGNORECASE,
)

HEDGE_RE = re.compile(
    r"(?:\bapprox(?:\.|imately|imate)?|\babout\b|\baround\b|\broughly\b|"
    r"\bestimat(?:e|ed|es)\b|\best\.|\breportedly\b|\breported\b|\bbetween\b|"
    r"\bover\b|\bunder\b|\bmore than\b|\bless than\b|\bat least\b|\bas of\b|"
    r"\beditorial estimate\b|\brange\b|\bup to\b)",
    re.IGNORECASE,
)

FILLER_WORDS = frozenset(
    {"actually", "basically", "just", "literally", "quite", "really", "simply", "truly", "very"}
)
FILLER_PHRASES = (
    "in fact",
    "of course",
    "needless to say",
    "it is important to note",
    "it is worth noting",
    "it's worth noting",
    "in many ways",
    "at the end of the day",
)

PLACEHOLDER_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bwill (?:be )?updated?\b", re.IGNORECASE),
    re.compile(r"\bto be (?:updated|confirmed|announced|added)\b", re.IGNORECASE),
    re.compile(r"\bupdate soon\b", re.IGNORECASE),
    re.compile(r"\bno data found\b", re.IGNORECASE),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bTBA\b", re.IGNORECASE),
    re.compile(r"\bTODO\b", re.IGNORECASE),
    re.compile(r"\blorem ipsum\b", re.IGNORECASE),
    re.compile(r"\{\{|\}\}"),
    re.compile(r"\[insert\b[^\]]*\]", re.IGNORECASE),
    re.compile(r"\bplaceholder\b", re.IGNORECASE),
    re.compile(r"\bXXX+\b"),
)
WEAK_TABLE_CELLS = frozenset(
    {
        "unknown",
        "n/a",
        "na",
        "tbd",
        "tba",
        "will update",
        "will be updated",
        "will update soon",
        "update soon",
        "no data",
        "no data found",
        "not available",
        "not yet",
        "none yet",
    }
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
    "No",
    "approx",
    "Inc",
    "Ltd",
    "Co",
    "Ft",
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Sept",
    "Oct",
    "Nov",
    "Dec",
)

WORD_RE = re.compile(r"[^\W_]+(?:['\u2019\-][^\W_]+)*", re.UNICODE)
SENTENCE_END_RE = re.compile(r"[.!?]+[\"')\]\u201d\u2019]*(?=\s|$)")
LIST_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
HEADING_RE = re.compile(r"^#{1,6}(?:\s+|$)")
RULE_RE = re.compile(r"^(?:[-*_]\s*){3,}$")
FENCE_RE = re.compile(r"^(```|~~~)")
URL_RE = re.compile(r"https?://[^\s<>]+")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
CAPTION_RE = re.compile(r"^(?:\*[^*].*\*|_[^_].*_)$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")


@dataclass
class Issue:
    severity: str
    code: str
    message: str
    line: int
    section: str = ""
    paragraph: int | None = None
    sentence: int | None = None
    excerpt: str = ""


@dataclass
class Block:
    kind: str
    line: int
    lines: list[str] = field(default_factory=list)
    text: str = ""
    level: int = 0
    rows: list[list[str]] = field(default_factory=list)
    valid: bool = True
    table_problem: str = ""


@dataclass
class Section:
    heading: str
    line: int
    role: str
    order: int
    blocks: list[Block] = field(default_factory=list)


@dataclass
class ProseRecord:
    text: str
    line: int
    label: str
    kind: str


@dataclass
class Report:
    passed: bool
    title: str
    sections: list[str]
    section_roles: dict[str, str]
    metadata_fields: list[str]
    faq_count: int
    table_count: int
    paragraphs: int
    sentences: int
    words: int
    errors: int
    warnings: int
    paragraph_word_counts: list[int]
    paragraph_lines: list[int]
    paragraph_labels: list[str]
    min_words: int
    max_words: int
    max_sentence_words: int
    min_faq: int
    issues: list[Issue]

    def to_dict(self) -> dict:
        return asdict(self)


def words_in(text: str) -> list[str]:
    """Return countable words, keeping contractions and hyphenated words whole."""
    return WORD_RE.findall(text)


def clean_inline(text: str, *, keep_urls: bool = False) -> str:
    """Turn one line of Markdown prose or a table cell into plain text."""
    text = re.sub(r"<!--.*?-->", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    if not keep_urls:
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


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _build_table(raw_rows: list[list[str]], start_line: int, raw_lines: list[str]) -> Block:
    rows = [[clean_inline(cell, keep_urls=True) for cell in row] for row in raw_rows]
    if len(raw_rows) < 2:
        return Block(
            kind="table",
            line=start_line,
            lines=raw_lines,
            rows=rows,
            valid=False,
            table_problem="Table needs a header row and a Markdown separator row.",
        )

    separator = raw_rows[1]
    separator_ok = len(separator) == 2 and all(
        SEPARATOR_CELL_RE.match(cell.replace(" ", "")) for cell in separator
    )
    if not separator_ok:
        return Block(
            kind="table",
            line=start_line,
            lines=raw_lines,
            rows=rows,
            valid=False,
            table_problem=(
                "Tables must have exactly two columns and a Markdown separator row "
                "such as '| --- | --- |'."
            ),
        )

    column_count = len(separator)
    if len(raw_rows[0]) != column_count:
        return Block(
            kind="table",
            line=start_line,
            lines=raw_lines,
            rows=rows,
            valid=False,
            table_problem=f"Header row has {len(raw_rows[0])} column(s); separator has {column_count}.",
        )
    for row_number, row in enumerate(raw_rows[2:], start=3):
        if len(row) != column_count:
            return Block(
                kind="table",
                line=start_line,
                lines=raw_lines,
                rows=rows,
                valid=False,
                table_problem=f"Table row {row_number} has {len(row)} column(s); expected {column_count}.",
            )
    return Block(kind="table", line=start_line, lines=raw_lines, rows=rows, valid=True)


def parse_blocks(text: str) -> list[Block]:
    """Parse Markdown into headings, paragraphs, blockquotes, tables and images."""
    lines = text.splitlines()
    index = _strip_front_matter(lines)
    blocks: list[Block] = []

    while index < len(lines):
        raw = lines[index]
        stripped = raw.strip()
        line_number = index + 1

        if not stripped:
            index += 1
            continue

        if FENCE_RE.match(stripped):
            marker = stripped[:3]
            index += 1
            while index < len(lines) and not lines[index].strip().startswith(marker):
                index += 1
            index += 1
            continue

        if stripped.startswith("<!--"):
            if "-->" in stripped:
                index += 1
            else:
                index += 1
                while index < len(lines) and "-->" not in lines[index]:
                    index += 1
                index += 1
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            heading_text = clean_inline(heading_match.group(2)).rstrip("#").strip()
            blocks.append(Block(kind="heading", line=line_number, level=level, text=heading_text))
            index += 1
            continue

        if RULE_RE.match(stripped):
            index += 1
            continue

        if stripped.startswith("|"):
            table_lines: list[str] = []
            start_line = line_number
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index].strip())
                index += 1
            raw_rows = [_split_table_row(line) for line in table_lines]
            blocks.append(_build_table(raw_rows, start_line, table_lines))
            continue

        if LIST_RE.match(stripped):
            index += 1
            continue

        image_match = IMAGE_RE.match(stripped)
        if image_match:
            blocks.append(Block(kind="image", line=line_number, lines=[stripped], text=clean_inline(stripped)))
            index += 1
            continue

        if stripped.startswith(">"):
            quote_lines: list[str] = []
            start_line = line_number
            while index < len(lines) and lines[index].strip().startswith(">"):
                content = lines[index].strip()
                while content.startswith(">"):
                    content = content[1:].lstrip()
                quote_lines.append(content)
                index += 1
            cleaned_lines = [clean_inline(line) for line in quote_lines]
            cleaned_lines = [line for line in cleaned_lines if line]
            blocks.append(
                Block(
                    kind="blockquote",
                    line=start_line,
                    lines=quote_lines,
                    text=" ".join(cleaned_lines),
                )
            )
            continue

        paragraph_lines: list[str] = []
        start_line = line_number
        while index < len(lines):
            candidate = lines[index].strip()
            if not candidate:
                break
            if (
                HEADING_RE.match(candidate)
                or RULE_RE.match(candidate)
                or candidate.startswith("|")
                or LIST_RE.match(candidate)
                or candidate.startswith(">")
                or FENCE_RE.match(candidate)
                or candidate.startswith("<!--")
                or IMAGE_RE.match(candidate)
            ):
                break
            paragraph_lines.append(candidate)
            index += 1

        cleaned_lines = [clean_inline(line) for line in paragraph_lines]
        cleaned_lines = [line for line in cleaned_lines if line]
        if not cleaned_lines:
            continue
        if len(paragraph_lines) == 1 and CAPTION_RE.match(paragraph_lines[0]):
            blocks.append(Block(kind="caption", line=start_line, lines=paragraph_lines, text=cleaned_lines[0]))
        else:
            blocks.append(
                Block(
                    kind="paragraph",
                    line=start_line,
                    lines=paragraph_lines,
                    text=" ".join(cleaned_lines),
                )
            )

    return blocks


def classify_heading(text: str) -> str:
    """Map an H2 heading to a profile section role, or return an empty string."""
    for role, pattern in ROLE_PATTERNS:
        if pattern.search(text):
            return role
    return ""


def _metadata_matches(text: str) -> list[tuple[int, int, str]]:
    matches: list[tuple[int, int, str]] = []
    for key, pattern in METADATA_LABEL_PATTERNS:
        for match in pattern.finditer(text):
            matches.append((match.start(), match.end(), key))
    matches.sort(key=lambda item: item[0])
    return matches


def _line_starts_metadata_label(cleaned_line: str) -> bool:
    """Return True only when a line begins with 'Label:' or 'Label |', not ordinary prose."""
    for _, pattern in METADATA_LABEL_PATTERNS:
        match = pattern.match(cleaned_line)
        if match and re.match(r"^\s*(?::|：|\||-|–|—)", cleaned_line[match.end():]):
            return True
    return False


def _parse_metadata_line(cleaned_line: str, metadata: dict[str, str]) -> bool:
    matches = _metadata_matches(cleaned_line)
    if not matches or matches[0][0] != 0:
        return False
    _, end, key = matches[0]
    value = cleaned_line[end:].strip().lstrip(":：-–—| ").strip()
    if key not in metadata or (not metadata[key] and value):
        metadata[key] = value
    return True


def _parse_metadata_table(block: Block, metadata: dict[str, str]) -> bool:
    if not block.valid:
        return False
    found = False
    for row in block.rows[2:]:
        if len(row) < 2:
            continue
        label = clean_inline(row[0])
        value = clean_inline(row[1])
        matches = _metadata_matches(label)
        if matches:
            metadata[matches[0][2]] = value
            found = True
    return found


def _extract_prelude(
    prelude_blocks: list[Block], metadata: dict[str, str]
) -> list[Block]:
    """Separate metadata, optional standfirst and intro paragraphs before the first H2."""
    intro_blocks: list[Block] = []
    metadata_seen = False
    standfirst_used = False

    for block in prelude_blocks:
        if block.kind not in {"paragraph", "blockquote", "table"}:
            continue

        if block.kind == "table":
            if _parse_metadata_table(block, metadata):
                metadata_seen = True
            continue

        raw_lines = block.lines or [block.text]
        cleaned_lines = [clean_inline(line) for line in raw_lines]
        cleaned_lines = [line for line in cleaned_lines if line]
        if not cleaned_lines:
            continue

        if any(_line_starts_metadata_label(line) for line in cleaned_lines):
            for line in cleaned_lines:
                if _line_starts_metadata_label(line):
                    _parse_metadata_line(line, metadata)
            metadata_seen = True
            continue

        if not metadata_seen and not standfirst_used and len(cleaned_lines) == 1:
            standfirst_used = True
            continue

        intro_blocks.append(block)

    return intro_blocks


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


def _short_excerpt(text: str, limit: int = 170) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def _validate_faq_section(section: Section, issues: list[Issue], min_faq: int) -> int:
    entries: list[dict] = []
    current: dict | None = None

    for block in section.blocks:
        if block.kind == "heading" and block.level in (3, 4):
            current = {"question": block, "answers": []}
            entries.append(current)
            continue
        if current is not None and block.kind in {"paragraph", "blockquote"} and block.text.strip():
            current["answers"].append(block)

    for entry in entries:
        question: Block = entry["question"]
        if not question.text.strip().endswith("?"):
            issues.append(
                Issue(
                    severity="error",
                    code="faq_question_format",
                    message="FAQ questions should be H3 headings that end with a question mark.",
                    line=question.line,
                    section=section.heading,
                    excerpt=_short_excerpt(question.text),
                )
            )
        answers: list[Block] = entry["answers"]
        if not answers:
            issues.append(
                Issue(
                    severity="error",
                    code="faq_missing_answer",
                    message="FAQ question has no answer paragraph. Add a short, direct answer below the heading.",
                    line=question.line,
                    section=section.heading,
                    excerpt=_short_excerpt(question.text),
                )
            )
        elif len(words_in(answers[0].text)) < 4:
            issues.append(
                Issue(
                    severity="error",
                    code="faq_missing_answer",
                    message="FAQ answer is too short. Write a complete answer of at least four words.",
                    line=answers[0].line,
                    section=section.heading,
                    excerpt=_short_excerpt(answers[0].text),
                )
            )

    if len(entries) < min_faq:
        issues.append(
            Issue(
                severity="error",
                code="faq_too_few",
                message=(
                    f"FAQ has {len(entries)} question(s). Add at least {min_faq} H3 questions "
                    "(6-9 recommended), each followed by a short answer."
                ),
                line=section.line,
                section=section.heading,
            )
        )
    return len(entries)


def validate_text(
    text: str,
    *,
    min_words: int = DEFAULT_MIN_WORDS,
    max_words: int = DEFAULT_MAX_WORDS,
    max_sentence_words: int = DEFAULT_MAX_SENTENCE_WORDS,
    min_faq: int = DEFAULT_MIN_FAQ,
    allow_warnings: bool = False,
) -> Report:
    """Validate a Personage-style profile article and return a structured report."""
    if min_words < 1 or max_words < min_words or max_sentence_words < 1 or min_faq < 1:
        raise ValueError("Limits must be positive, and max_words must be at least min_words.")

    blocks = parse_blocks(text)
    issues: list[Issue] = []

    h1_blocks = [block for block in blocks if block.kind == "heading" and block.level == 1]
    title = h1_blocks[0].text if h1_blocks else ""
    if not h1_blocks:
        issues.append(
            Issue(
                severity="error",
                code="missing_title",
                message="Add one H1 title with the subject's name.",
                line=1,
                section="title",
            )
        )
    elif len(h1_blocks) > 1:
        issues.append(
            Issue(
                severity="error",
                code="multiple_titles",
                message="Use only one H1 title for the profile.",
                line=h1_blocks[1].line,
                section="title",
                excerpt=_short_excerpt(h1_blocks[1].text),
            )
        )

    first_h2_index = next(
        (
            index
            for index, block in enumerate(blocks)
            if block.kind == "heading" and block.level == 2
        ),
        None,
    )
    if first_h2_index is None:
        prelude_blocks = blocks
        body_blocks: list[Block] = []
    else:
        prelude_blocks = blocks[:first_h2_index]
        body_blocks = blocks[first_h2_index:]

    metadata: dict[str, str] = {}
    intro_blocks = _extract_prelude(prelude_blocks, metadata)
    header_line = prelude_blocks[0].line if prelude_blocks else 1

    for key, label in REQUIRED_METADATA:
        if key not in metadata:
            issues.append(
                Issue(
                    severity="error",
                    code="metadata_missing",
                    message=(
                        f"Metadata header is missing '{label}'. Add '**{label}:** value' "
                        "in the blockquote under the title."
                    ),
                    line=header_line if first_h2_index is None else blocks[first_h2_index].line,
                    section="metadata",
                )
            )
        elif not metadata[key].strip():
            issues.append(
                Issue(
                    severity="error",
                    code="metadata_empty",
                    message=f"Metadata field '{label}' has no value.",
                    line=header_line,
                    section="metadata",
                )
            )

    if metadata.get("updated") and not UPDATED_DATE_RE.search(metadata["updated"]):
        issues.append(
            Issue(
                severity="error",
                code="metadata_date",
                message="Updated should be a full date such as 'Dec 30, 2026' or '30 December 2026'.",
                line=header_line,
                section="metadata",
                excerpt=_short_excerpt(f"Updated: {metadata['updated']}"),
            )
        )

    sections: list[Section] = []
    current_section: Section | None = None
    for block in body_blocks:
        if block.kind == "heading" and block.level == 2:
            current_section = Section(
                heading=block.text,
                line=block.line,
                role=classify_heading(block.text),
                order=len(sections),
            )
            sections.append(current_section)
        elif current_section is not None:
            current_section.blocks.append(block)

    role_sections: dict[str, Section] = {}
    role_positions: dict[str, int] = {}
    for section in sections:
        if not section.role:
            continue
        if section.role in role_sections:
            issues.append(
                Issue(
                    severity="error",
                    code="duplicate_section",
                    message=(
                        f"Section role '{ROLE_LABELS.get(section.role, section.role)}' appears more than once. "
                        "Keep one section for each role."
                    ),
                    line=section.line,
                    section=section.heading,
                    excerpt=_short_excerpt(section.heading),
                )
            )
            continue
        role_sections[section.role] = section
        role_positions[section.role] = section.order

    for role in REQUIRED_ROLES:
        if role not in role_sections:
            issues.append(
                Issue(
                    severity="error",
                    code="missing_section",
                    message=(
                        f"Required section '{ROLE_LABELS[role]}' is missing. "
                        f"Add a matching H2 section (role: {role})."
                    ),
                    line=header_line,
                    section="structure",
                )
            )

    if all(role in role_positions for role in CORE_ORDER):
        for earlier, later in zip(CORE_ORDER, CORE_ORDER[1:]):
            if role_positions[earlier] > role_positions[later]:
                issues.append(
                    Issue(
                        severity="error",
                        code="section_order",
                        message=(
                            f"'{ROLE_LABELS[later]}' should come after '{ROLE_LABELS[earlier]}'. "
                            "Use the standard section order."
                        ),
                        line=role_sections[later].line,
                        section=role_sections[later].heading,
                    )
                )
    for optional_role in OPTIONAL_ROLES:
        if (
            optional_role in role_positions
            and "career" in role_positions
            and "networth" in role_positions
            and not (role_positions["career"] < role_positions[optional_role] < role_positions["networth"])
        ):
            issues.append(
                Issue(
                    severity="error",
                    code="section_order",
                    message=(
                        f"Place '{ROLE_LABELS[optional_role]}' between the career section and Net Worth."
                    ),
                    line=role_sections[optional_role].line,
                    section=role_sections[optional_role].heading,
                )
            )

    if "faq" in role_sections and role_positions["faq"] != len(sections) - 1:
        issues.append(
            Issue(
                severity="error",
                code="faq_not_last",
                message="The Common Questions (FAQ) section must be the last H2 section in the article.",
                line=role_sections["faq"].line,
                section=role_sections["faq"].heading,
            )
        )

    records: list[ProseRecord] = []
    seen_sentences: dict[str, int] = {}

    def check_prose(block: Block, label: str, kind: str) -> None:
        text_value = clean_inline(block.text)
        if not text_value:
            return
        word_count = len(words_in(text_value))
        records.append(ProseRecord(text=text_value, line=block.line, label=label, kind=kind))
        paragraph_number = len(records)

        if word_count < min_words or word_count > max_words:
            direction = "too short" if word_count < min_words else "too long"
            issues.append(
                Issue(
                    severity="error",
                    code="paragraph_word_count",
                    message=(
                        f"Paragraph has {word_count} words ({direction}). Target {TARGET_WORDS} words; "
                        f"allowed range is {min_words}-{max_words}."
                    ),
                    line=block.line,
                    section=label,
                    paragraph=paragraph_number,
                    excerpt=_short_excerpt(text_value),
                )
            )

        if not re.search(r"[.!?][\"')\]\u201d\u2019]*$", text_value):
            issues.append(
                Issue(
                    severity="error",
                    code="missing_punctuation",
                    message="Paragraph does not end with a full stop, question mark or exclamation mark.",
                    line=block.line,
                    section=label,
                    paragraph=paragraph_number,
                    excerpt=_short_excerpt(text_value),
                )
            )

        for sentence_number, (_, sentence) in enumerate(split_sentences(text_value), start=1):
            tokens = words_in(sentence)
            lower_sentence = sentence.lower()

            if len(tokens) > max_sentence_words:
                issues.append(
                    Issue(
                        severity="warning",
                        code="sentence_too_long",
                        message=(
                            f"Sentence has {len(tokens)} words. Aim for 12-25 words and keep "
                            f"sentences at {max_sentence_words} or fewer."
                        ),
                        line=block.line,
                        section=label,
                        paragraph=paragraph_number,
                        sentence=sentence_number,
                        excerpt=_short_excerpt(sentence),
                    )
                )

            for phrase in FILLER_PHRASES:
                if re.search(rf"\b{re.escape(phrase)}\b", lower_sentence):
                    issues.append(
                        Issue(
                            severity="warning",
                            code="filler",
                            message=f"Filler phrase found: '{phrase}'. Cut it or replace it with a real fact.",
                            line=block.line,
                            section=label,
                            paragraph=paragraph_number,
                            sentence=sentence_number,
                            excerpt=_short_excerpt(sentence),
                        )
                    )

            filler_hits: list[str] = []
            for token in tokens:
                lower_token = token.lower()
                if lower_token in FILLER_WORDS and lower_token not in filler_hits:
                    filler_hits.append(lower_token)
            for token in filler_hits:
                issues.append(
                    Issue(
                        severity="warning",
                        code="filler",
                        message=f"Possible filler word found: '{token}'. Remove it or use a concrete detail.",
                        line=block.line,
                        section=label,
                        paragraph=paragraph_number,
                        sentence=sentence_number,
                        excerpt=_short_excerpt(sentence),
                    )
                )

            normalized = re.sub(r"[^a-z0-9]+", " ", lower_sentence).strip()
            if normalized:
                if normalized in seen_sentences:
                    first_paragraph = seen_sentences[normalized]
                    issues.append(
                        Issue(
                            severity="warning",
                            code="repeated_sentence",
                            message=(
                                f"Sentence repeats paragraph {first_paragraph}. "
                                "Cut the duplicate or replace it with a fresh verified fact."
                            ),
                            line=block.line,
                            section=label,
                            paragraph=paragraph_number,
                            sentence=sentence_number,
                            excerpt=_short_excerpt(sentence),
                        )
                    )
                else:
                    seen_sentences[normalized] = paragraph_number

    def scan_block(block: Block, label: str) -> None:
        if block.kind == "table" and not block.valid:
            issues.append(
                Issue(
                    severity="error",
                    code="table_malformed",
                    message=(
                        f"Malformed Markdown table: {block.table_problem} "
                        "Use a two-column table with a header row and '| --- | --- |'."
                    ),
                    line=block.line,
                    section=label,
                    excerpt=_short_excerpt(block.lines[0] if block.lines else ""),
                )
            )

        if block.kind == "image":
            image_match = IMAGE_RE.search(block.lines[0]) if block.lines else None
            if image_match and not image_match.group(1).strip():
                issues.append(
                    Issue(
                        severity="warning",
                        code="image_missing_alt",
                        message="Image is missing alt text. Describe the image briefly inside ![alt text](url).",
                        line=block.line,
                        section=label,
                        excerpt=_short_excerpt(block.lines[0]),
                    )
                )

        if block.kind == "table":
            raw_parts = [clean_inline(line, keep_urls=True) for line in block.lines]
        elif block.kind == "blockquote":
            raw_parts = [clean_inline(line) for line in block.lines]
        else:
            raw_parts = [block.text]
        raw_parts = [part for part in raw_parts if part]

        reported_patterns: set[str] = set()
        for part in raw_parts:
            for pattern in PLACEHOLDER_PATTERNS:
                match = pattern.search(part)
                if match and pattern.pattern not in reported_patterns:
                    reported_patterns.add(pattern.pattern)
                    issues.append(
                        Issue(
                            severity="error",
                            code="placeholder_text",
                            message=(
                                f"Placeholder text '{match.group(0)}' found. Replace it with a verified fact, "
                                "or use 'Private' or 'Not publicly disclosed'."
                            ),
                            line=block.line,
                            section=label,
                            excerpt=_short_excerpt(part),
                        )
                    )

        if block.kind == "table":
            for row in block.rows[2:]:
                for cell in row:
                    weak_value = clean_inline(cell).strip().strip(".").lower()
                    if weak_value in WEAK_TABLE_CELLS:
                        issues.append(
                            Issue(
                                severity="error",
                                code="placeholder_text",
                                message=(
                                    f"Weak table value '{clean_inline(cell).strip()}'. Use 'Private', "
                                    "'Not publicly disclosed', or remove the row."
                                ),
                                line=block.line,
                                section=label,
                                excerpt=_short_excerpt(" | ".join(row)),
                            )
                        )

    for block in prelude_blocks:
        scan_block(block, "Header")
    for section in sections:
        for block in section.blocks:
            scan_block(block, section.heading)

    if len(intro_blocks) < 2:
        issues.append(
            Issue(
                severity="error",
                code="intro_too_few",
                message=(
                    "Add at least two intro paragraphs between the metadata block and the first H2 section. "
                    "The first should identify the subject and why they matter; the second should preview the profile."
                ),
                line=blocks[first_h2_index].line if first_h2_index is not None else header_line,
                section="intro",
            )
        )
    for block in intro_blocks:
        check_prose(block, "intro", "intro")

    faq_count = 0
    for section in sections:
        is_primary = role_sections.get(section.role) is section
        if section.role == "faq":
            if is_primary:
                faq_count = _validate_faq_section(section, issues, min_faq)
            continue
        if section.role not in REQUIRED_ROLES and section.role not in OPTIONAL_ROLES:
            continue
        if not is_primary:
            continue

        tables = [block for block in section.blocks if block.kind == "table" and block.valid]
        prose_blocks = [
            block
            for block in section.blocks
            if block.kind in {"paragraph", "blockquote"} and clean_inline(block.text)
        ]

        if not tables:
            issues.append(
                Issue(
                    severity="error",
                    code="missing_table",
                    message=(
                        "This section needs at least one valid two-column quick-fact table. "
                        "Use a header row and a '| --- | --- |' separator row."
                    ),
                    line=section.line,
                    section=section.heading,
                )
            )
        else:
            minimum_rows = 1 if section.role == "social" else 2
            total_rows = sum(max(0, len(table.rows) - 2) for table in tables)
            if total_rows < minimum_rows:
                issues.append(
                    Issue(
                        severity="error",
                        code="table_too_few_rows",
                        message=(
                            f"Quick-fact table has {total_rows} data row(s). "
                            f"Add at least {minimum_rows} useful row(s)."
                        ),
                        line=tables[0].line,
                        section=section.heading,
                    )
                )
            for table in tables:
                for row in table.rows[2:]:
                    if any(not cell.strip() for cell in row):
                        issues.append(
                            Issue(
                                severity="error",
                                code="table_empty_cell",
                                message="Table row has an empty cell. Fill it with a verified value or remove the row.",
                                line=table.line,
                                section=section.heading,
                                excerpt=_short_excerpt(" | ".join(row) if row else ""),
                            )
                        )

        if not prose_blocks:
            issues.append(
                Issue(
                    severity="error",
                    code="missing_prose",
                    message=(
                        "This section needs at least one short prose paragraph before or after the table. "
                        "Do not rely on table data alone."
                    ),
                    line=section.line,
                    section=section.heading,
                )
            )
        for block in prose_blocks:
            check_prose(block, section.heading, "body")

        if section.role == "networth":
            evidence_parts: list[str] = [clean_inline(block.text) for block in prose_blocks]
            for table in tables:
                for row in table.rows[2:]:
                    evidence_parts.extend(row)
            if not HEDGE_RE.search(" ".join(evidence_parts)):
                issues.append(
                    Issue(
                        severity="warning",
                        code="net_worth_unhedged",
                        message=(
                            "Net worth section has no estimate language. Use 'approx.', 'estimated', "
                            "'about', 'reported' or 'as of' so readers know the figure is not official."
                        ),
                        line=section.line,
                        section=section.heading,
                    )
                )

    table_count = sum(
        1 for section in sections for block in section.blocks if block.kind == "table" and block.valid
    )
    paragraph_word_counts = [len(words_in(record.text)) for record in records]
    total_sentences = sum(len(split_sentences(record.text)) for record in records)
    total_words = sum(paragraph_word_counts)

    errors = sum(1 for issue in issues if issue.severity == "error")
    warnings = sum(1 for issue in issues if issue.severity == "warning")
    passed = errors == 0 and (allow_warnings or warnings == 0)

    return Report(
        passed=passed,
        title=title,
        sections=[section.heading for section in sections],
        section_roles={role: section.heading for role, section in role_sections.items()},
        metadata_fields=[key for key, _ in REQUIRED_METADATA if metadata.get(key)],
        faq_count=faq_count,
        table_count=table_count,
        paragraphs=len(records),
        sentences=total_sentences,
        words=total_words,
        errors=errors,
        warnings=warnings,
        paragraph_word_counts=paragraph_word_counts,
        paragraph_lines=[record.line for record in records],
        paragraph_labels=[record.label for record in records],
        min_words=min_words,
        max_words=max_words,
        max_sentence_words=max_sentence_words,
        min_faq=min_faq,
        issues=issues,
    )


def _format_issue(issue: Issue) -> list[str]:
    location = f"line {issue.line}"
    if issue.section:
        location += f", section '{issue.section}'"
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
    title = report.title or "(untitled)"
    lines = [
        f"{status}: {title}",
        (
            f"Summary: {len(report.sections)} section(s), {report.table_count} table(s), "
            f"{report.faq_count} FAQ item(s), {report.paragraphs} prose paragraph(s), "
            f"{report.sentences} sentence(s), {report.words} prose word(s)"
        ),
        "Sections:",
    ]
    if report.sections:
        for role_name, heading in report.section_roles.items():
            lines.append(f"  - {role_name}: {heading}")
    else:
        lines.append("  (none found)")

    lines.append(f"Paragraph word counts (target {TARGET_WORDS}; allowed {report.min_words}-{report.max_words}):")
    if not report.paragraph_word_counts:
        lines.append("  (no prose paragraphs found)")
    for number, (count, line_number, label) in enumerate(
        zip(report.paragraph_word_counts, report.paragraph_lines, report.paragraph_labels), start=1
    ):
        if count < report.min_words:
            state = "TOO SHORT"
        elif count > report.max_words:
            state = "TOO LONG"
        else:
            state = "OK"
        lines.append(f"  Paragraph {number} (line {line_number}, {label}): {count} words [{state}]")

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
        description="Validate Personage-style biography and net-worth profile articles.",
    )
    parser.add_argument("file", help="Markdown draft to check. Use - for standard input.")
    parser.add_argument(
        "--min-words",
        type=int,
        default=DEFAULT_MIN_WORDS,
        help="Minimum words per prose paragraph (default: 25).",
    )
    parser.add_argument(
        "--max-words",
        type=int,
        default=DEFAULT_MAX_WORDS,
        help="Maximum words per prose paragraph (default: 90).",
    )
    parser.add_argument(
        "--max-sentence-words",
        type=int,
        default=DEFAULT_MAX_SENTENCE_WORDS,
        help="Soft maximum words per sentence (default: 38).",
    )
    parser.add_argument(
        "--min-faq",
        type=int,
        default=DEFAULT_MIN_FAQ,
        help="Minimum number of H3 FAQ questions with answers (default: 5).",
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

    if args.min_words < 1 or args.max_words < args.min_words or args.max_sentence_words < 1 or args.min_faq < 1:
        parser.error(
            "Limits must be positive, --max-words must be at least --min-words, and --min-faq must be positive."
        )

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
        min_faq=args.min_faq,
        allow_warnings=args.allow_warnings,
    )

    if args.json:
        print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(format_report(report))
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
