---
name: simple-article-writer
description: >-
  Write clear, easy-to-read articles on any topic using strictly one-clause
  simple sentences, everyday words, and body paragraphs of 45-60 words.
  Use when the user asks for a simple article, plain-language explainer,
  accessible blog post, or a rewrite of dense text into easy sentences, or
  when every body paragraph must pass a deterministic Python style validator.
---

# Simple Article Writer

Write accurate articles that are easy to read once. Every body sentence has
exactly one independent clause and one main idea. Every body paragraph has
45-60 words, with no filler. A bundled Python validator enforces the contract.

## Trigger description

Use this skill when the user asks for any of these:

- A simple article, blog post, explainer, guide, or summary on any topic.
- A rewrite of dense or academic text into short, clear sentences.
- Plain-English content for a general audience, students, or busy readers.
- An article with strict paragraph word counts or measurable readability.

Do not use this skill for poetry, dialogue-heavy fiction, legal contracts, or
any request where the user explicitly wants long, complex sentences.

## Inputs and delivery

- Topic: the subject of the article.
- Reader: who will read it (default: a general adult reader).
- Purpose: inform, explain, compare, or persuade with facts.
- Length: number of body paragraphs or approximate total words (default: 3-5 paragraphs).
- Format: Markdown by default.
- Ask at most one short question, and only when a missing detail would change the article substantially.

Deliver the finished article in the requested format. Keep research notes,
Fact Banks, Paragraph Maps, Sentence Banks, word counts, and validator logs
outside the final article body unless the user asks to see them.

## Non-negotiable writing rules

These apply to every body paragraph. Titles and section headings do not count
toward paragraph word counts, but should still be short and clear.

1. **Simple sentences only.** Each sentence must contain exactly one independent clause and one main idea. Target 6-14 words per sentence. Never exceed 18 words.
2. **No compound sentences.** Do not join clauses with `and`, `but`, `or`, `so`, `yet`, `for`, `nor`, or a semicolon. The validator is conservative and flags these seven coordinator words anywhere in the body, including lists and prepositional phrases. Rewrite them. For example, change "care for" to "tend" and "bread and butter" to two ideas or a different phrase.
3. **No complex sentences.** Do not use subordinate clauses. The validator flags these words anywhere in the body: `because`, `although`, `while`, `since`, `if`, `when`, `which`, `that`, `who`, `where`, `after`, `before`, `as`, `whereas`, `despite`, `though`. Rewrite the idea as separate simple sentences.
4. **Clean phrasing.** Avoid participial clauses (`Walking to work, ...`, `..., checking the list`). Use at most one comma per sentence, and prefer zero. Do not stack modifiers before a noun; use one clear modifier.
5. **Easy vocabulary.** Prefer short, common, concrete words. The validator warns about words of 12 or more letters or four or more estimated syllables. Replace them with simpler words. If a technical term is essential, explain it in the next simple sentence and rerun with `--allow-term TERM`; use that flag sparingly and never for connector words.
6. **Strict paragraph length.** Every body paragraph must contain 45-60 words, inclusive. Aim for 52. Never add filler, vague praise, or repeated claims to reach the minimum.
7. **Truth first.** Never invent a fact, date, number, name, quote, price, result, or source. If a detail cannot be verified, leave it out. Never break one fact into false pieces just to add words.
8. **Prose only in the body.** The validator checks prose paragraphs. Headings, lists, tables, images, fenced code, and HTML comments are ignored. Write the article body as complete paragraphs, not bullet lists.

## Mandatory 8-step workflow

Follow these steps in this exact order. Do not skip a step. Write the drafted
article to a file so the validator can read it.

### 1. Research

Identify the topic, reader, purpose, length, and angle. Gather accurate facts
from reliable sources. Prefer primary sources, official records, direct
interviews, and trusted reporting. Cross-check names, dates, numbers, and
claims. Record the source for every factual statement. For non-factual or
personal-knowledge topics, treat the user's supplied facts as the sources and
do not invent more. If the user supplies research notes, use them first and
flag gaps instead of guessing.

### 2. Fact Bank

Extract atomic facts into a private Fact Bank. Each entry must contain one
idea, one verifiable claim, and a source tag. Split multi-idea notes into
separate entries. Mark uncertain entries as `UNVERIFIED` and leave them out of
the article. Aim for 5-8 facts per planned paragraph. Use
`references/article-plan.md` as the template.

### 3. Paragraph Map

Choose one small subtopic for each paragraph and group related Fact Bank
entries under it. Order paragraphs in a clear sequence: time, cause and
effect, general to specific, or problem to solution. Target 52 words per
paragraph, with a hard range of 45-60 words. Plan enough facts for each
paragraph so the target is reached with substance, not padding. If a planned
paragraph is thin, return to Research before drafting.

### 4. Sentence Bank

Convert each mapped fact into one standalone simple sentence with easy words.
Each sentence must make sense alone, contain one independent clause, express
one main idea, and avoid every banned word, semicolon, participial phrase,
and stacked modifier. Aim for 6-14 words per sentence. Record word counts and
check that each paragraph's planned sentences total 45-60 words. Use
`references/article-plan.md` and `references/style-rules.md`.

### 5. Draft

Assemble the Sentence Bank into paragraphs under short, clear headings. Do not
add new facts during drafting. Use one blank line between paragraphs. Keep
headings outside the paragraph word count. Save the draft as Markdown or plain
text, for example `draft.md`. Read it once for flow and factual accuracy
before running the validator.

### 6. Python Validator

Run the bundled validator from the skill folder:

```bash
python3 scripts/validator.py draft.md
```

If `python3` is not available on Windows, use `python scripts/validator.py draft.md`.
The validator prints per-paragraph word counts, then errors and warnings with
the exact line, paragraph, sentence, code, and excerpt. Exit code `0` means
0 errors and 0 warnings. Exit code `1` means the draft failed. Exit code `2`
means the command or input file could not be read.

Never claim validation passed unless you actually ran the script and saw
`Result: PASS (0 errors, 0 warnings)`.

### 7. Fix

Fix every error and every warning. Use the validator output as a checklist:

- **`paragraph_word_count`**: rewrite the paragraph to 45-60 words. If short, add a verified fact from the Fact Bank or merge related facts. If long, cut repetition, vague wording, and weak details, or move a complete fact to a neighboring paragraph.
- **`compound_conjunction`**: remove the coordinator. Split the sentence into two simple sentences or rewrite the phrase (for example, `care for` becomes `tend`).
- **`subordinator`**: split the complex sentence into separate simple sentences. State the reason, time, condition, or contrast in its own sentence.
- **`semicolon`**: replace the semicolon with a period and start a new simple sentence, or rewrite the sentence.
- **`multiple_commas`**: split the sentence or cut the list. Keep at most one comma, preferably none.
- **`participial_phrase`**: turn the participial phrase into its own simple sentence with a clear subject.
- **`missing_punctuation`**: end every sentence with a period, question mark, or exclamation mark.
- **`sentence_too_long`**: split the sentence into two or more simple sentences.
- **`sentence_too_short`**: merge the idea with a related sentence in a simple, direct way, or expand it with a real detail.
- **`hard_word`**: replace the word using `references/word-choice-guide.md`. If the term is essential, explain it in the next sentence and rerun with `--allow-term TERM`.
- **`filler` / `repeated_sentence`**: delete the filler or repeated idea. Replace it only with a real, verified fact.
- **`stacked_modifiers`**: keep one clear modifier and move other details into a new simple sentence.

After fixing, recount each paragraph. Do not pad with fluff, do not split one fact into empty claims, and do not introduce unverified information.

### 8. Re-validate

Run the validator again after every round of fixes:

```bash
python3 scripts/validator.py draft.md
```

Repeat steps 6-8 until the script exits with code `0` and prints
`Result: PASS (0 errors, 0 warnings)` and every paragraph is `[OK]`.
Only then deliver the article. If Python is unavailable, do not pretend the
gate passed; give the draft plus a clear statement that automated validation
could not run.

## Paragraph length playbook

- **Under 45 words:** add a verified, relevant fact from the Fact Bank; add one concrete detail or number already sourced; merge a thin paragraph with a closely related one.
- **Over 60 words:** cut repeated ideas, weak adjectives, filler, and vague setup; remove a side detail that belongs in another paragraph; move one complete fact to a neighboring paragraph when the logic stays clear.
- **Never:** add empty praise, repeat a claim in new words, invent a detail, count headings as body words, or use a bullet list in the body.

Counting rule: the validator counts words in prose paragraphs after removing Markdown markup. Headings, list items, tables, images, code fences, and HTML comments are not counted.

## Final quality checklist

- [ ] Every body sentence has one independent clause and one main idea.
- [ ] No coordinator from the banned list appears in the body.
- [ ] No subordinator from the banned list appears in the body.
- [ ] No semicolons; no more than one comma in any sentence; no participial clauses.
- [ ] No stacked modifiers and no filler words or phrases.
- [ ] Every body paragraph has 45-60 words, with 52 as the target.
- [ ] Facts, names, dates, numbers, and quotes are verified and consistent.
- [ ] Validator result is `PASS (0 errors, 0 warnings)` with every paragraph `[OK]`.
- [ ] Article body is free of private notes, research logs, and validator output.

## Reference map

- `references/article-plan.md`: templates and guidance for Research, Fact Bank, Paragraph Map, and Sentence Bank.
- `references/style-rules.md`: detailed do/don't rules with before/after sentence splits.
- `references/word-choice-guide.md`: hard word to easy alternative table.
- `templates/article-template.md`: blank draft template ready for copying.
- `examples/good-example.md`: two 52-word paragraphs that pass with 0 errors and 0 warnings.
- `examples/bad-example.md`: intentionally flawed draft that fails validation.
- `prompts/generic-agent-prompt.md`: standalone prompt for agents without skill-folder support.
- `scripts/validator.py`: zero-dependency Python 3 validator.
- `tests/test_validator.py`: automated unittest suite.
- `skill.yaml`: structured package metadata and entry points.
