# simple-article-writer

A reusable, production-ready agent skill for writing clear, easy-to-read
articles on any topic. It combines a strict style contract, an 8-step agent
workflow, planning references, examples, and a zero-dependency Python
validator.

Version: **1.0.0** | Runtime for validation: **Python 3.8+** | Validator dependencies: **none**

## What it guarantees

- **Simple sentences only:** one independent clause and one main idea per sentence.
- **No compound sentences:** no clause joins with `and`, `but`, `or`, `so`, `yet`, `for`, `nor`, or `;`.
- **No complex sentences:** no subordinate clauses with `because`, `although`, `while`, `since`, `if`, `when`, `which`, `that`, `who`, `where`, `after`, `before`, `as`, `whereas`, `despite`, or `though`.
- **Clean phrasing:** no participial phrases, at most one comma per sentence, no stacked modifiers.
- **Easy vocabulary:** short everyday words; warnings for hard words and filler.
- **Strict paragraph length:** every body paragraph is 45-60 words, inclusive, with 52 as the target and no padding allowed.
- **Verification gate:** delivery requires the validator to exit 0 with `Result: PASS (0 errors, 0 warnings)`.

The validator is deliberately conservative. It flags the listed connector
words anywhere in the body, even when a word is used as a preposition or list
joiner. This avoids ambiguous borderline sentences. Rewrite such phrases or
split them into separate simple sentences.

## Folder map

```text
simple-article-writer/
|-- SKILL.md                          Main agent instructions, rules, and 8-step workflow
|-- skill.yaml                        Structured metadata, entry points, and defaults
|-- README.md                         Overview, loading guide, folder map, and CLI usage
|-- references/
|   |-- article-plan.md               Templates for Fact Bank, Paragraph Map, and Sentence Bank
|   |-- style-rules.md                Exhaustive do/don't rules with before/after splits
|   `-- word-choice-guide.md          Hard word to easy alternative table
|-- templates/
|   `-- article-template.md           Ready-to-use blank draft template
|-- examples/
|   |-- good-example.md               Two 52-word paragraphs; passes with 0 errors and 0 warnings
|   `-- bad-example.md                Flawed draft; fails with compound, complex, comma, and word-count violations
|-- prompts/
|   `-- generic-agent-prompt.md       Standalone copy-paste prompt for agents without skill-folder support
|-- scripts/
|   `-- validator.py                  Zero-dependency Python 3 validator
`-- tests/
    `-- test_validator.py             Automated unittest suite (10 tests)
```

## How to load the skill

### Skill-aware agents

Copy or reference the `simple-article-writer/` folder in the agent's skills
directory, then select the skill by name. The agent should read `SKILL.md`
first. Its YAML front matter gives the trigger description. For example, in a
skills folder:

```bash
cp -r simple-article-writer ~/skills/simple-article-writer
```

Trigger phrases include "write a simple article", "plain-English explainer",
"rewrite in simple sentences", and "easy-to-read blog post".

### Agents that cannot load skill folders

1. Attach or make the `simple-article-writer/` folder available to the agent.
2. Copy the prompt from `prompts/generic-agent-prompt.md` into the chat.
3. Fill in the topic, reader, purpose, and paragraph count.

The prompt is self-contained. It still asks the agent to run
`scripts/validator.py` when the folder is attached.

### Manual use

Read `SKILL.md`, copy `templates/article-template.md`, plan with
`references/article-plan.md`, draft, then run the validator. For a quick model
of the target style, compare `examples/good-example.md` with
`examples/bad-example.md`.

## The 8-step workflow

1. **Research** - Gather accurate facts from reliable sources.
2. **Fact Bank** - Extract atomic, single-idea facts with source tags.
3. **Paragraph Map** - Group facts into paragraphs targeting 45-60 words.
4. **Sentence Bank** - Convert each fact into a standalone simple sentence with easy words.
5. **Draft** - Assemble the paragraphs cleanly without adding new facts.
6. **Python Validator** - Run `python3 scripts/validator.py draft.md`.
7. **Fix** - Rewrite flagged sentences and adjust word counts without fluff.
8. **Re-validate** - Rerun until the validator reports 0 errors and 0 warnings.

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
| `--min-words N` | `45` | Minimum words per body paragraph. |
| `--max-words N` | `60` | Maximum words per body paragraph. |
| `--max-sentence-words N` | `18` | Soft limit for sentence length warnings. |
| `--allow-term WORD` | none | Exempt an essential technical term from hard-word warnings. Repeat for more terms. Never exempts connectors. |
| `--allow-warnings` | off | Exit 0 when only warnings remain. The skill workflow requires 0 warnings, so leave this off for delivery. |
| `--json` | off | Print a machine-readable JSON report. |
| `--version` | - | Print the validator version. |
| `-` as file | - | Read the draft from standard input. |

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Pass: 0 errors and 0 warnings (or warnings allowed with `--allow-warnings`). |
| `1` | Validation failed: at least one error, or at least one warning in default strict mode. |
| `2` | Input, file, or command-line problem. |

### Passing output

```text
PASS: 2 body paragraph(s), 17 sentence(s), 104 word(s)
Paragraph word counts (target 45-60):
  Paragraph 1 (line 3): 52 words [OK]
  Paragraph 2 (line 5): 52 words [OK]
Errors (0):
  none
Warnings (0):
  none
Result: PASS (0 errors, 0 warnings)
```

### Failing output

Each issue reports the exact source line, paragraph number, sentence number,
error code, message, and a sentence excerpt:

```text
  - line 3, paragraph 1, sentence 1 [compound_conjunction]: Coordinating conjunction 'and' found. ...
      > Walking into the office, Maya started her day and she felt tired; ...
```

## Checks performed

**Errors**

- `paragraph_word_count` - paragraph outside 45-60 words.
- `semicolon` - `;` found in a sentence.
- `compound_conjunction` - any of `and`, `but`, `or`, `so`, `yet`, `for`, `nor` appears in the body.
- `subordinator` - any of `because`, `although`, `while`, `since`, `if`, `when`, `which`, `that`, `who`, `where`, `after`, `before`, `as`, `whereas`, `despite`, `though` appears in the body.
- `multiple_commas` - more than one comma in a sentence (commas inside numbers such as `1,000` are ignored).
- `participial_phrase` - obvious opening or comma-attached `-ing`/`-ed` participial pattern.
- `missing_punctuation` - sentence lacks a final `.`, `?`, or `!`.
- `no_paragraphs` - no prose body was found.

**Warnings** (fail the default 0/0 gate)

- `sentence_too_long` - more than 18 words.
- `sentence_too_short` - fewer than 3 words.
- `hard_word` - lowercase word with 12+ letters or 4+ estimated syllables.
- `filler` - filler word or phrase.
- `stacked_modifiers` - three modifier-like words in a row.
- `repeated_sentence` - exact repeated sentence.

## Markdown handling

The validator checks prose body paragraphs. It skips YAML front matter,
headings, horizontal rules, list items, table rows, fenced code blocks, and
HTML comments. Images and link URLs are removed before counting, while link
text remains. Paragraphs wrapped across multiple lines are joined before
checking, and each issue still points to the source line where the sentence
starts. See the docstring in `scripts/validator.py` for exact behavior.

## Run the tests and examples

Run these commands from the `simple-article-writer/` folder:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validator.py examples/good-example.md
python3 scripts/validator.py examples/bad-example.md
```

Expected results:

- All 10 tests pass.
- `examples/good-example.md` passes with `52 words [OK]` for both paragraphs and `0 errors, 0 warnings`.
- `examples/bad-example.md` fails with exit code 1 and flags `paragraph_word_count`, `semicolon`, `compound_conjunction`, `subordinator`, `multiple_commas`, and `participial_phrase`.

## Package metadata

`skill.yaml` contains the structured name, version, description, tags,
entry points, scripts, resources, test command, defaults, and the ordered
8-step workflow. It uses simple portable YAML and has no runtime dependencies.

## Design notes

- The validator is a deterministic guardrail, not a grammar parser. A human or
  agent still checks factual accuracy and the one-main-idea rule.
- Planning references and sentence banks stay private. Only the finished
  article is delivered.
- No paragraph length is met with filler. If a paragraph cannot reach 45 words
  with real facts, add research or merge it with a related paragraph.
- Filler and paragraph bounds are checked deterministically; vocabulary
  warnings use a small syllable heuristic so they stay dependency-free.
