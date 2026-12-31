# simple-article-writer

A reusable, production-ready agent skill for writing polished **Personage-style
biography and net-worth profile articles**. It combines a strict editorial
format, an 8-step research workflow, planning references, a complete profile
template, a passing model profile, and a zero-dependency Python validator.

Version: **2.0.0** | Runtime for validation: **Python 3.8+** | Validator dependencies: **none**

> The package keeps its original `simple-article-writer` name for compatibility.
> Version 2.0 writes structured personage profiles instead of one-clause simple
> paragraphs.

## What it produces

A finished article has this shape:

1. `# {Name}` with a one-line descriptor
2. Metadata blockquote: **From the desk**, **Born**, **Age**, **Net worth**, **Updated**
3. Two short intro paragraphs
4. **Short Bio / Wiki** - prose + quick-fact table
5. **Age and Birthplace** - prose + table
6. **Height and Physical Description** - prose + table
7. **Relationship and Marital Status** - prose + table
8. **Educational Background** - prose + table
9. **Professional Life and Controversy** - 1-2 prose paragraphs + table
10. **Career Achievements** - optional prose + table
11. **Social Media** - optional prose + table
12. **Net Worth and Salary Information** - 1-2 prose paragraphs + hedge language + table
13. **Common Questions About {Name}** - required final section with 6-9 H3 questions and short answers

See `examples/good-example.md` for a complete passing profile.

## What it guarantees

- **Complete header:** one H1, a standfirst and metadata with From the desk, Born, Age, Net worth and a full Updated date.
- **Required structure:** all eight core H2 roles are present and in the standard order; the FAQ is last.
- **Scannable data:** every data section has a valid two-column table and at least one prose paragraph.
- **Required FAQ:** at least five H3 questions ending in `?`, each followed by a short answer (6-9 recommended).
- **Readable prose:** every non-FAQ prose paragraph is 25-90 words, with 45-70 as the target.
- **Clean copy:** placeholder text, weak table values and empty cells fail; filler words, repeated sentences and overlong sentences warn.
- **Financial care:** the net worth section must use estimate or date language such as `approx.`, `estimated`, `about` or `as of`.
- **Verification gate:** delivery requires the validator to exit 0 with `Result: PASS (0 errors, 0 warnings)`.

The validator is a deterministic format and copy guardrail, not a fact checker.
The writer still verifies every fact and reads for accuracy, tone and privacy.

## Folder map

```text
simple-article-writer/
|-- SKILL.md                          Main agent instructions, format, rules and 8-step workflow
|-- skill.yaml                        Structured metadata, entry points, defaults and workflow
|-- README.md                         Overview, loading guide, folder map and CLI usage
|-- references/
|   |-- article-plan.md               Fact Bank, section plan and FAQ planning templates
|   |-- style-rules.md                Format, tone, table and FAQ rules with rewrites
|   `-- word-choice-guide.md          Editorial phrase bank, hedging language and words to avoid
|-- templates/
|   `-- article-template.md           Complete blank Personage profile skeleton
|-- examples/
|   |-- good-example.md               Full Jhegson Mendez profile; passes with 0 errors and 0 warnings
|   `-- bad-example.md                Flawed profile; fails with structural, table, placeholder and FAQ errors
|-- prompts/
|   `-- generic-agent-prompt.md       Standalone copy-paste prompt for agents without skill-folder support
|-- scripts/
|   `-- validator.py                  Zero-dependency Python 3 profile validator
`-- tests/
    `-- test_validator.py             Automated unittest suite (15 tests)
```

## How to load the skill

### Skill-aware agents

Copy or reference the `simple-article-writer/` folder in the agent's skills
directory, then select the skill by name. The agent should read `SKILL.md`
first. Its YAML front matter gives the trigger description.

```bash
cp -r simple-article-writer ~/skills/simple-article-writer
```

Trigger phrases include "write a celebrity biography", "athlete profile",
"who is [name]", "net worth article", "influencer wiki profile" and "rewrite
this bio in the Personage format".

### Agents that cannot load skill folders

1. Attach or make the `simple-article-writer/` folder available to the agent.
2. Copy the prompt from `prompts/generic-agent-prompt.md` into the chat.
3. Fill in the subject, desk name and update date.

The prompt is self-contained. It still asks the agent to run
`scripts/validator.py` when the folder is attached.

### Manual use

Read `SKILL.md`, copy `templates/article-template.md`, plan with
`references/article-plan.md`, draft, then run the validator. For a quick model
of the target format, read `examples/good-example.md` and compare it with
`examples/bad-example.md`.

## The 8-step workflow

1. **Research** - Gather facts from reliable sources and note the update date.
2. **Fact Bank** - Record atomic facts by section, with source and status.
3. **Section Plan** - Map facts to required sections; plan privacy and estimates.
4. **Draft tables and FAQ** - Build quick-fact tables and 6-9 short Q&A items.
5. **Draft prose** - Write the two intro paragraphs and one tight paragraph per data section.
6. **Assemble Markdown** - Put the header, sections and FAQ in order; save `draft.md`.
7. **Python Validator** - Run `python3 scripts/validator.py draft.md`.
8. **Fix and re-validate** - Rerun until 0 errors and 0 warnings.

## CLI usage

Run from the `simple-article-writer/` folder:

```bash
python3 scripts/validator.py draft.md
```

On Windows, use `python scripts/validator.py draft.md` if `python3` is not
available. The validator also works from any directory:

```bash
python3 /path/to/simple-article-writer/scripts/validator.py /path/to/draft.md
```

### Options

| Option | Default | Purpose |
| --- | --- | --- |
| `--min-words N` | `25` | Minimum words per non-FAQ prose paragraph. |
| `--max-words N` | `90` | Maximum words per non-FAQ prose paragraph. |
| `--max-sentence-words N` | `38` | Soft limit for sentence length warnings. |
| `--min-faq N` | `5` | Minimum H3 FAQ questions with answers. |
| `--allow-warnings` | off | Exit 0 when only warnings remain. Delivery requires 0 warnings, so leave this off. |
| `--json` | off | Print a machine-readable JSON report. |
| `--version` | - | Print the validator version. |
| `-` as file | - | Read the draft from standard input. |

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Pass: 0 errors and 0 warnings (or warnings allowed with `--allow-warnings`). |
| `1` | Validation failed: at least one error, or at least one warning in strict mode. |
| `2` | Input, file or command-line problem. |

### Passing output

```text
PASS: Jhegson Mendez
Summary: 10 section(s), 9 table(s), 9 FAQ item(s), 13 prose paragraph(s), 49 sentence(s), 726 prose word(s)
Sections:
  - bio: Jhegson Mendez Short Bio
  - age: How old is Jhegson Mendez?
  - physical: Jhegson Mendez Height and Physical Description
  - relationship: Jhegson Mendez Relationship and Marital Status
  - education: Jhegson Mendez Educational Backgrounds
  - career: Jhegson Mendez's Professional Life and Controversy
  - achievements: Jhegson Mendez Career Achievements
  - social: Jhegson Mendez Social Media
  - networth: Jhegson Mendez Net Worth and Salary Information
  - faq: Common Questions About Jhegson Mendez
Paragraph word counts (target 45-70; allowed 25-90):
  Paragraph 1 (line 11, intro): 47 words [OK]
  ...
Errors (0):
  none
Warnings (0):
  none
Result: PASS (0 errors, 0 warnings)
```

### Failing output

Each issue reports the source line, section role or label, and an excerpt:

```text
  - line 9, section 'Bakhar Nabieva Wiki' [table_malformed]: Malformed Markdown table: ...
      > | **Real Name** | Bakhar Nabieva |
```

## Checks performed

**Errors**

- `missing_title` / `multiple_titles` - the article needs exactly one H1 title.
- `metadata_missing` / `metadata_empty` - From the desk, Born, Age, Net worth or Updated is missing or blank.
- `metadata_date` - Updated does not contain a full date such as `Dec 30, 2026`.
- `missing_section` - a required role has no matching H2 section.
- `duplicate_section` - two H2 headings map to the same role.
- `section_order` - core sections are out of order, or achievements/social media are outside the career-to-net-worth span.
- `faq_not_last` - another H2 appears after Common Questions.
- `intro_too_few` - fewer than two intro paragraphs before the first H2.
- `placeholder_text` - placeholder phrases (`will update`, `TBD`, `No Data Found`, `{{...}}`, etc.) or weak table cells (`Unknown`, `N/A`, `Not Yet`, etc.).
- `table_malformed` - missing separator row, fewer than two columns, or mismatched column counts.
- `missing_table` - a data section has no valid table.
- `table_too_few_rows` - fewer than two data rows, or fewer than one for the optional social media section.
- `table_empty_cell` - a table row contains an empty cell.
- `missing_prose` - a data section has no prose paragraph.
- `paragraph_word_count` - a non-FAQ prose paragraph is outside 25-90 words.
- `missing_punctuation` - a prose paragraph does not end with `.`, `?` or `!`.
- `faq_too_few` - fewer than five FAQ questions.
- `faq_question_format` - an FAQ H3 heading does not end with `?`.
- `faq_missing_answer` - an FAQ question has no answer, or the answer is under four words.

**Warnings** (fail the default 0/0 gate)

- `sentence_too_long` - a prose sentence exceeds 38 words.
- `filler` - an empty filler word or phrase appears in prose.
- `repeated_sentence` - the exact sentence appears again in prose.
- `image_missing_alt` - an image has no alt text.
- `net_worth_unhedged` - the net worth section lacks estimate or date language.

## Markdown handling

The validator parses Markdown into headings, paragraphs, blockquotes, tables,
images, captions and lists. It skips YAML front matter, fenced code blocks,
HTML comments, lists and horizontal rules. Image lines and italic caption lines
are not counted as prose paragraphs. A leading standfirst and metadata
blockquote are recognized before the intro paragraphs. Table rows are excluded
from prose word counts, and FAQ answer paragraphs are checked only for presence
and brevity, not counted toward the prose word limit. See the docstring in
`scripts/validator.py` for exact behavior.

## Run the tests and examples

Run these commands from the `simple-article-writer/` folder:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validator.py examples/good-example.md
python3 scripts/validator.py examples/bad-example.md
```

Expected results:

- All 15 tests pass.
- `examples/good-example.md` passes with 0 errors and 0 warnings: 10 sections, 9 tables, 9 FAQ items and 13 prose paragraphs.
- `examples/bad-example.md` fails with exit code 1 and reports metadata, section, table, placeholder, paragraph, FAQ and filler issues.

## Package metadata

`skill.yaml` contains the structured name, version, description, tags, entry
points, validator options, resources, test command, defaults and the ordered
8-step workflow. It uses portable YAML and has no runtime dependencies.

## Design notes

- The validator is a deterministic guardrail, not a grammar parser or fact
  checker. The writer still verifies every fact and reviews tone and privacy.
- Planning notes and research logs stay private. Only the finished article is
  delivered.
- No paragraph length is met with filler. If a section is thin, research more
  or write a tighter, sourced paragraph.
- Net worth estimates must be hedged. The validator warns when the net worth
  section has no estimate or date language.
- Placeholders such as `Will update soon`, `No Data Found` and `Unknown` table
  cells are rejected in favor of verified values or clear privacy language.
