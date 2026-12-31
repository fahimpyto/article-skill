---
name: simple-article-writer
description: >-
  Write polished, factual biography and net-worth profile articles in the
  Personage editorial format: a metadata header, two intro paragraphs,
  quick-fact tables for bio, age, height, relationships, education, career,
  achievements, social media and net worth, and a required Common Questions
  FAQ. Use when the user asks for a celebrity biography, athlete profile,
  influencer wiki, "who is" article, net worth profile, or a rewrite in this
  format.
---

# Personage Profile Article Writer

Write publication-ready biography and net-worth profiles in the Personage
editorial format shown by the bundled `examples/good-example.md`. The package
keeps the name `simple-article-writer` for compatibility; version 2.0 writes
structured personage profiles, not one-clause simple paragraphs.

Every finished profile has a metadata header, two short intro paragraphs,
quick-fact tables, career and net-worth sections, and a **required Common
Questions FAQ as the final section**. A bundled Python validator gates
delivery at 0 errors and 0 warnings.

## Trigger description

Use this skill when the user asks for any of these:

- A celebrity biography, wiki-style bio, "who is X" article, or athlete profile.
- A net worth, salary, earnings, or lifestyle profile of a public figure.
- An influencer or social-media personality profile.
- A rewrite of rough notes or an outdated bio into the Personage profile format.
- A profile article with quick-fact tables and a Common Questions FAQ.

Do not use this skill for general blog posts, product reviews, hard news
reports, poetry, legal contracts, or academic papers unless the user asks for
a biography/profile article.

## Inputs and delivery

- Subject: the person being profiled (required).
- Desk: default `The Personage Editorial`; use the user's desk name when given.
- Updated date: use the user's date or today's date. Write a full date such as
  `Dec 30, 2026`. Never leave an old update date on refreshed copy.
- Format: Markdown by default.
- Audience: general adult readers who want a fast, reliable overview.
- Length: one complete profile; 6-9 FAQ items recommended (5 minimum).
- Ask at most one short question, and only when a missing detail would change
  the article substantially. Otherwise research and begin.

Deliver the finished article only. Keep research notes, Fact Banks, section
plans, word counts and validator logs outside the final article body unless
the user asks to see them.

## Required profile anatomy

Keep this order. Heading wording may vary as long as the validator recognizes
the section role, but the patterns below are the default.

| # | Section / heading pattern | Role | Required? | Must include |
| --- | --- | --- | --- | --- |
| 1 | `# {Name}` + one-line descriptor + metadata blockquote | Title / header | Yes | H1, standfirst, From the desk, Born, Age, Net worth, Updated |
| 2 | Two intro paragraphs (no heading) | Intro | Yes | Who the subject is, why notable, what the profile covers |
| 3 | `## {Name} Short Bio` or `## {Name} Wiki` | `bio` | Yes | Prose intro + quick-fact table |
| 4 | `## How old is {Name}?` or `## {Name} Age and Birthplace` | `age` | Yes | Prose + table with birth date, age, birthplace |
| 5 | `## {Name} Height and Physical Description` | `physical` | Yes | Prose + table with height, weight, build/position |
| 6 | `## {Name} Relationship and Marital Status` | `relationship` | Yes | Prose + table; keep private details private |
| 7 | `## {Name} Educational Background` | `education` | Yes | Prose + table; use academy/training when formal schooling is private |
| 8 | `## {Name} Professional Life and Controversy` | `career` | Yes | 1-2 prose paragraphs + table; documented controversies only |
| 9 | `## {Name} Career Achievements` or `Career Highlights` | `achievements` | Optional | Prose + table; omit only when genuinely not applicable |
| 10 | `## {Name} Social Media` | `social` | Optional | Prose + table; omit if no public account exists |
| 11 | `## {Name} Net Worth and Salary Information` | `networth` | Yes | 1-2 prose paragraphs + table; hedged estimate and "as of" year |
| 12 | `## Common Questions About {Name}` | `faq` | Yes, final | 6-9 H3 questions, each followed by a short direct answer |

Rules for the anatomy:

- The FAQ is **never optional** and must be the last H2 section.
- Include "Career Achievements" and "Social Media" whenever relevant. If both
  are present, place them after the career section and before net worth.
- For non-athletes, keep the same roles but adapt labels: "Position" becomes
  "Profession", "Club" becomes "Company" or "Platform", "Career Achievements"
  becomes "Career Highlights", and physical details cover only public facts.
- Every data section needs both prose and at least one valid two-column table.
  The `social` table may have one row; other tables need at least two rows.
- Never drop a required section just because a detail is private. Keep the
  section and write `Private` or `Not publicly disclosed`, with a short factual
  explanation in prose.

### Metadata block

Place the standfirst and metadata blockquote directly under the H1, before the
intro paragraphs:

```markdown
# Jhegson Mendez

Ecuadorian defensive midfielder who joined Mamelodi Sundowns in December 2026 after starring for Independiente del Valle.

> **From the desk:** The Personage Editorial  
> **Born:** Apr 26, 1997  
> **Age:** 29 years (as of December 2026)  
> **Net worth:** Approx. $3 million (estimated)  
> **Updated:** Dec 30, 2026
```

Use two trailing spaces after each metadata line (except the last) to force
line breaks. All five fields are required. `Updated` must include a full date.

### Quick-fact tables

Use GFM two-column tables with a Markdown separator row. The header row may
have blank cells:

```markdown
|  |  |
| --- | --- |
| **Full Name** | Jhegson Sebastián Méndez Carabalí |
| **Nickname** | Sebas |
| **Born** | 26 April 1997 |
```

Keep labels short and values specific. Do not leave cells empty. Do not use
`Unknown`, `N/A`, `TBD`, or `Will update soon`; use `Private`,
`Not publicly disclosed`, or omit the row.

### FAQ section

```markdown
## Common Questions About Jhegson Mendez

### Who is Jhegson Méndez?

Ecuadorian defensive midfielder who joined Mamelodi Sundowns in December 2026 after returning to Independiente del Valle.
```

- Use H3 question headings ending with `?`.
- Put one concise answer paragraph under each question.
- Answer directly in 1-3 sentences. Repeating facts from the body is expected.
- Aim for 6-9 questions; 5 is the hard minimum. Cover who, age, birthplace,
  relationship status, net worth, career/clubs, major achievements and social
  media.

### Optional images

Place images inside a section, not in the metadata header. Use descriptive alt
text and an italic caption on the next line:

```markdown
![Jhegson Méndez in action for Orlando City](https://example.com/jhegson-mendez.jpg)
*Jhegson Méndez in action for Orlando City*
```

Alt text is required. Captions are ignored by the paragraph word-count check.

## Style contract

1. **Voice:** third-person, neutral, factual and scannable. Write like a clean
   reference profile, not a fan post, press release or listicle. No first-person
   commentary, hype, promises or "Let's check" transitions.
2. **Prose length:** every non-FAQ prose paragraph has 25-90 words. Target
   45-70 words. FAQ answers are exempt and should be short (usually 8-30 words).
3. **Sentences:** clear and varied. Target 12-25 words; the validator warns
   above 38 words. Compound and complex sentences are allowed when they stay
   easy to follow. End every paragraph with proper punctuation.
4. **Intro:** two short paragraphs before the first H2. The first
   identifies the subject and achievement; the second gives birth/age context
   and previews what the profile covers.
5. **No filler:** avoid `very`, `really`, `actually`, `basically`, `literally`,
   `simply`, `truly`, `quite`, `just`, and empty phrases such as `in fact`,
   `of course`, `it is worth noting`, or `at the end of the day`. Replace them
   with dates, numbers, roles or concrete facts.
6. **No placeholders:** never publish `will update`, `TBD`, `TODO`,
   `No Data Found`, `Unknown` table cells, `[insert ...]`, `{{...}}` or
   `lorem ipsum`. Use a privacy-safe phrase or omit the row.
7. **Truth first:** every name, date, score, fee, follower count, salary and
   award must come from a reliable source. Never invent a fact to fill a table
   or paragraph. Mark estimates as estimates.
8. **Time-sensitive facts:** date every age, net worth, follower count and
   contract status. Use "as of [Month Year]" in prose and tables. Refresh stale
   numbers and mention the outdated figure when it helps the reader.
9. **Conflicting figures:** when reliable sources disagree, state both with
   attribution, for example: "Wikipedia lists 37 caps, while SuperSport reports
   38 in December 2026." Do not silently pick one.
10. **Privacy and sensitivity:** do not publish unverified addresses, phone
    numbers, private family details, minor children's names, health conditions
    or relationship claims. Say the detail is private. For controversies, use
    only documented, newsworthy facts and attributed allegations; otherwise
    state that no major controversy is recorded.
11. **Consistency:** use one spelling for the subject's name in headings and
    use consistent pronouns, dates, units and currency. Fix typos and grammar
    before delivery; do not copy errors from source tables.
12. **Net worth caution:** always use hedging language such as `approx.`,
    `estimated`, `about`, `reported`, `roughly` or `as of`. Explain what is
    verified (contracts, public earnings, valuations) and what is an editorial
    estimate. Never present a guessed figure as official.

## Mandatory 8-step workflow

Follow these steps in order. Do not skip validation.

### 1. Research

Identify the subject, desk, audience and update date. Gather facts from
reliable sources: official sites, league or club records, verified social
accounts, reputable news coverage and established statistical databases.
Cross-check names, birth date, age, height, career history, achievements,
followers and financial figures. Prefer primary sources and recent reporting
for time-sensitive facts. Keep a source note for every claim.

### 2. Fact Bank

Build a private Fact Bank organized by section role. Each row holds one
verifiable claim, its source and the date checked. Mark uncertain or
unverified rows `UNVERIFIED` and leave them out of the article. Suggested
coverage: 5-8 facts for bio, 4-6 for age, 4-6 for physical, 3-5 for
relationship, 3-5 for education, 6-12 for career, 4-8 for achievements, 2-4
for social media, 5-8 for net worth, and enough facts for 6-9 FAQ answers. Use
`references/article-plan.md` as the planning template.

### 3. Section Plan

Map Fact Bank rows to the required section roles. Confirm that every required
section has enough verified material for a table and at least one prose
paragraph. If the education section is thin, look for academy, training or
youth-team facts. If net worth is thin, separate verified earnings from
estimates and avoid inventing a total. If relationship details are private,
plan a privacy-safe statement. For optional sections, omit them only when they
are genuinely not applicable.

### 4. Draft tables and FAQ

Build the quick-fact tables first, using verified values and units. Draft 6-9
FAQ questions and short answers from facts already in the bank. Decide which
facts are estimates, which are disputed and which are private. Keep all
formatting consistent.

### 5. Draft prose

Write the standfirst and two intro paragraphs. Write one tight prose paragraph
(45-70 words target) for every data section; use two paragraphs for career and
net worth when there is enough verified material. Attribute disagreements,
hedge financial estimates and keep private matters private. Do not add new
facts while drafting prose.

### 6. Assemble Markdown

Put the sections in the required order: metadata header, intro, bio, age,
physical, relationship, education, career, achievements, social media, net
worth, FAQ. Use H2 for sections and H3 for FAQ questions. Put the FAQ last.
Keep tables valid and metadata lines correctly broken. Save the draft, for
example as `draft.md`.

Read the draft once for factual accuracy, smooth transitions and pronoun
consistency. Then run the validator.

### 7. Python Validator

Run the bundled validator from the skill folder:

```bash
python3 scripts/validator.py draft.md
```

On Windows, use `python scripts/validator.py draft.md` if `python3` is not
available. The validator prints a section summary, per-paragraph word counts,
then errors and warnings with line, section and excerpt. Exit code `0` means
0 errors and 0 warnings; `1` means the draft failed; `2` means the file or
command could not be read.

Never claim validation passed unless you ran the script and saw
`Result: PASS (0 errors, 0 warnings)`.

### 8. Fix and re-validate

Fix every error and warning using the fix playbook below. Then rerun the
validator. Repeat until the script exits with code `0`, prints
`Result: PASS (0 errors, 0 warnings)`, and every prose paragraph is `[OK]`.

Only then deliver the article. If Python is unavailable, do not pretend the
gate passed; deliver the draft with a clear statement that automated
validation could not run.

## Validator fix playbook

| Code | Severity | Meaning | Fix |
| --- | --- | --- | --- |
| `missing_title` / `multiple_titles` | error | No H1, or more than one H1. | Use one `# {Name}` title. |
| `metadata_missing` / `metadata_empty` | error | A required header metadata field is absent or blank. | Add From the desk, Born, Age, Net worth and Updated in the header blockquote. |
| `metadata_date` | error | Updated is not a full date. | Use a date like `Dec 30, 2026`. |
| `missing_section` | error | A required role has no matching H2. | Add the section with its standard heading. |
| `duplicate_section` | error | Two H2 headings map to the same role. | Merge them and keep one section per role. |
| `section_order` | error | Sections are out of order. | Follow the required anatomy order. |
| `faq_not_last` | error | Another H2 appears after Common Questions. | Move the FAQ to the end. |
| `intro_too_few` | error | Fewer than two intro paragraphs before the first H2. | Add a lead paragraph and a profile-preview paragraph after the metadata. |
| `placeholder_text` | error | Placeholder copy or a weak table cell (`Unknown`, `TBD`, etc.). | Replace with a verified fact or `Private` / `Not publicly disclosed`. |
| `table_malformed` | error | Table lacks a valid separator or has mismatched columns. | Use `|  |  |`, then `| --- | --- |`, then two-cell rows. |
| `missing_table` | error | A data section has no valid table. | Add a two-column quick-fact table under the section intro. |
| `table_too_few_rows` | error | Table has fewer rows than the role requires. | Add verified rows (2 for most sections; 1 for social). |
| `table_empty_cell` | error | A table cell is blank. | Fill it or remove the row. |
| `missing_prose` | error | A data section has a table but no prose. | Add a 45-70 word explanatory paragraph. |
| `paragraph_word_count` | error | Prose paragraph is under 25 or over 90 words. | Add a verified detail or split/cut without filler. |
| `missing_punctuation` | error | Paragraph does not end with `.`, `?` or `!`. | Finish the sentence properly. |
| `faq_too_few` | error | Fewer than 5 FAQ questions. | Add H3 questions covering the core facts; 6-9 recommended. |
| `faq_question_format` | error | FAQ heading does not end with `?`. | Rewrite it as a direct question. |
| `faq_missing_answer` | error | FAQ question has no usable answer. | Add a 1-3 sentence answer paragraph. |
| `sentence_too_long` | warning | A prose sentence exceeds 38 words. | Split or tighten it. |
| `filler` | warning | Empty filler word or phrase. | Delete it or replace it with a concrete fact. |
| `repeated_sentence` | warning | Exact sentence repeats earlier in prose. | Cut the duplicate or rewrite the point with a fresh fact. |
| `image_missing_alt` | warning | Image has empty alt text. | Add a short description inside `![...]`. |
| `net_worth_unhedged` | warning | Net worth section lacks estimate language. | Add `approx.`, `estimated`, `about`, `reported` or `as of`. |

## Final quality checklist

- [ ] H1 title, standfirst and metadata blockquote (From the desk, Born, Age, Net worth, Updated) are present.
- [ ] Updated date is full and current.
- [ ] Two intro paragraphs appear before the first H2.
- [ ] All required sections are present and in order.
- [ ] Every data section has valid two-column table rows and at least one prose paragraph.
- [ ] Achievements and social media sit between career and net worth when present.
- [ ] Common Questions is the final H2 section with 6-9 H3 questions and short answers.
- [ ] Every fact, date, figure and quote is verified and consistent.
- [ ] Net worth, age, follower counts and contracts are dated and hedged.
- [ ] No placeholders, filler, typos, copied errors or invented details remain.
- [ ] Validator result is `PASS (0 errors, 0 warnings)` with every paragraph `[OK]`.

## Reference map

- `references/article-plan.md`: Fact Bank, section plan and FAQ planning templates.
- `references/style-rules.md`: detailed format, tone, table and FAQ rules with before/after rewrites.
- `references/word-choice-guide.md`: editorial phrase bank, hedging language and words to avoid.
- `templates/article-template.md`: complete blank Personage profile skeleton ready to copy.
- `examples/good-example.md`: full Jhegson Mendez profile that passes with 0 errors and 0 warnings.
- `examples/bad-example.md`: deliberately flawed profile that fails validation.
- `prompts/generic-agent-prompt.md`: standalone prompt for agents without skill-folder support.
- `scripts/validator.py`: zero-dependency Python 3 profile validator.
- `tests/test_validator.py`: automated unittest suite.
- `skill.yaml`: structured package metadata, defaults and entry points.
