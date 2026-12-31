# Personage Profile Style Rules: Do and Don't

These rules apply to every article produced with this skill. The aim is a
clean, trustworthy reference profile that a reader can scan in one sitting.
The model is the Jhegson Mendez profile in `examples/good-example.md`; the
older Bakhar Nabieva sample shows the same section idea but contains typos,
outdated facts and placeholder copy that this skill must not copy.

## 1. Overall shape

**Do** use this order:

1. `# {Name}`
2. One-line standfirst
3. Metadata blockquote with five fields
4. Two intro paragraphs
5. Short Bio / Wiki
6. Age and Birthplace
7. Height and Physical Description
8. Relationship and Marital Status
9. Educational Background
10. Professional Life and Controversy
11. Career Achievements (optional)
12. Social Media (optional)
13. Net Worth and Salary Information
14. Common Questions (required, last)

**Don't** invent a different structure, bury the FAQ in the middle, or mix
two roles into one section so that another required role disappears.

### Required roles and accepted headings

| Role | Example headings | Required? |
| --- | --- | --- |
| `bio` | `{Name} Short Bio`, `{Name} Wiki`, `{Name} Biography` | Yes |
| `age` | `How old is {Name}?`, `{Name} Age and Birthplace` | Yes |
| `physical` | `{Name} Height and Physical Description` | Yes |
| `relationship` | `{Name} Relationship and Marital Status`, `Marital Status and Affairs` | Yes |
| `education` | `{Name} Educational Background`, `Educational Qualifications` | Yes |
| `career` | `{Name} Professional Life and Controversy`, `Professional Life` | Yes |
| `achievements` | `{Name} Career Achievements`, `Career Highlights` | Optional |
| `social` | `{Name} Social Media` | Optional |
| `networth` | `{Name} Net Worth and Salary Information` | Yes |
| `faq` | `Common Questions About {Name}`, `Common Question of {Name}` | Yes, last |

## 2. Title, standfirst and metadata

**Do** keep the H1 to the subject's name. Put a one-line descriptor below it,
then a metadata blockquote with hard line breaks (two trailing spaces) and all
five fields:

```markdown
# Jhegson Mendez

Ecuadorian defensive midfielder who joined Mamelodi Sundowns in December 2026 after starring for Independiente del Valle.

> **From the desk:** The Personage Editorial  
> **Born:** Apr 26, 1997  
> **Age:** 29 years (as of December 2026)  
> **Net worth:** Approx. $3 million (estimated)  
> **Updated:** Dec 30, 2026
```

**Don't** omit fields, use a vague update date, or write the metadata as a
loose block of plain text with no labels:

```text
Updated: Recently
```

**Why:** the validator requires From the desk, Born, Age, Net worth and a full
Updated date. `metadata_date` fires when Updated has no full date.

## 3. Intro paragraphs

**Do** write two short paragraphs. The first identifies the subject and why
they matter. The second gives birth/age context and previews the profile.

**Do:**

> Jhegson Méndez is an Ecuadorian professional footballer who plays as a defensive midfielder for Mamelodi Sundowns in South Africa. He came through Independiente del Valle's academy and later played for Orlando City, Los Angeles FC, São Paulo and Elche. Sundowns officially unveiled him on 30 December 2026.
>
> He was born on 26 April 1997 in Mira, Ecuador, and is 29 years old in 2026. This profile covers his age, height, family, education, club career, Ecuador caps, social media and estimated net worth.

**Don't** open with hype, questions, first-person promises or "Let's check":

> Are you interested to know Bakhar Nabieva? She is one of the most promising fitness professional, bodybuilding athlete, fitness model, and Social media influencer of this time. Here we have covered her biography. Let's Check.

**Why:** hype and broken grammar lower trust. The validator also flags an intro
with fewer than two paragraphs (`intro_too_few`) and any prose paragraph
outside 25-90 words (`paragraph_word_count`).

## 4. Quick-fact tables

**Do** use a valid GFM two-column table in every data section. Blank header
cells are allowed:

```markdown
|  |  |
| --- | --- |
| **Full Name** | Jhegson Sebastián Méndez Carabalí |
| **Nickname** | Sebas |
| **Born** | 26 April 1997 |
```

**Don't** paste table-like rows without a separator row. This is the most
common low-quality pattern in old profiles:

```markdown
| **Real Name** | Bakhar Nabieva |
| **Nickname** | Miss Iron Bum |
| **Nationality** | Azerbaijan |
```

**Why:** without `| --- | --- |`, Markdown renderers do not treat the rows as a
table. The validator reports `table_malformed` and then `missing_table`.

### Table rules

- Use two columns: short bold label on the left, verified value on the right.
- Most tables need at least two data rows. The social media table may have one.
- Never leave a cell empty (`table_empty_cell`).
- Put units and dates inside the value: `1.80 m (5 ft 11 in)`, `225K followers as of Dec 30, 2026`.
- When sources disagree, put both values in the value cell with attribution:
  `1.80 m (5 ft 11 in) per FotMob; 1.75 m (5 ft 9 in) per Wikipedia`.
- Do not use `Unknown`, `N/A`, `TBD`, `No Data Found`, `Not Yet` or
  `Will update soon` as a value. Use `Private`, `Not publicly disclosed`, or
  remove the row.

## 5. Section prose

**Do** write one short paragraph (45-70 words target, 25-90 allowed) before or
after each table. It explains the table, adds context and links the facts into
a readable story.

**Do:**

> Méndez learned football in Independiente del Valle's academy from 2011 and reached the first team as a teenager. His formal schooling details stay private, while his football education came through Ecuador's youth structure. He represented Ecuador at under-17 and under-20 level, reaching the 2017 South American U-20 final. That pathway prepared him for senior international football.

**Don't** leave a section as a table with no prose, or dump a list of facts
with no explanation. The validator reports `missing_prose`.

**Don't** copy source errors such as:

- `People and her relatives often call him Miss Iron Bum.` (wrong pronoun)
- `She is one of the most promising fitness professional` (number agreement)
- `Brest size in inch` (typo)
- `Educational QualificationsEducational Level` (merged table labels)
- `western Ukraine'S Dnipropetrovsk Oblast` (capitalization and geography)

**Do** correct them using verified facts:

> She is known as Miss Iron Bum. She is a fitness model and bodybuilder from Azerbaijan.

## 6. Relationship and privacy

**Do** state only verified public information and explain limits plainly:

> Jhegson Méndez keeps his romantic life private and does not publish details about a partner. Older profile tables listed him as single. His public posts focus on club football, training and Ecuador duty rather than relationships.

**Do** use table values such as `Private; older profiles listed single`,
`None announced`, or `Not publicly disclosed`.

**Don't** invent a spouse, partner, child, address, health detail or family
name. Do not write `Will update soon` or `No Data Found`.

## 7. Education when records are private

**Do** keep the section and use the verified training route:

> His formal schooling details stay private, while his football education came through Ecuador's youth structure.

**Do** use academy, youth-team, apprenticeship or training facts in the table:

|  |  |
| --- | --- |
| **Football Academy** | Independiente del Valle (from 2011) |
| **Youth Teams** | Ecuador U17 and U20 |

**Don't** guess a school or degree, and do not drop the required section.

## 8. Career and controversy

**Do** summarize the path in chronological order, then note the current role
and any documented controversy. If there is none, say so:

> No major disciplinary controversy is recorded in his career.

**Don't** add rumours, unnamed allegations, sensational adjectives or
unsourced "scandals." If a controversy is documented, attribute it and keep
the language precise.

**Do** use two paragraphs when the career has enough verified material. Each
paragraph must still be 25-90 words.

## 9. Net worth and salary

**Do** hedge every estimate, name the as-of year and separate verified figures
from estimates:

> Jhegson Méndez's estimated net worth is about $3 million in 2026, matching recent published profiles. Spotrac lists roughly $2.25 million in MLS earnings from his Orlando City and LAFC contracts. His São Paulo, Independiente del Valle and Sundowns salaries are private, and Transfermarkt values him around €900,000 while FotMob lists €430,000. The net worth figure remains an editorial estimate.

**Do** mention stale ranges and why they changed:

> Older versions of this profile gave a broad range of $1 million to $7 million without a clear source. His 2022 LAFC contract carried a guaranteed salary of about $636,750.

**Don't** state a precise figure with no source or hedge:

> His net worth is $5 million.

**Why:** the validator warns with `net_worth_unhedged` when the section lacks
words such as `approx.`, `estimated`, `about`, `reported`, `roughly` or
`as of`.

## 10. Common Questions FAQ

**Do** use H3 questions ending in `?`, each followed by a direct answer
paragraph:

```markdown
### How old is Jhegson Méndez?

He was born on 26 April 1997 and is 29 years old as of December 2026.
```

**Do** write 6-9 questions. Cover:

- Who is the subject?
- How old are they?
- Where were they born?
- Are they married or dating anyone publicly?
- What is their net worth?
- What is their profession, club or company?
- What are their main achievements?
- What is their social media handle?

**Don't** put the FAQ before net worth or another section (`faq_not_last`).
**Don't** use fewer than five questions (`faq_too_few`), omit an answer
(`faq_missing_answer`), or write a non-question heading
(`faq_question_format`).

## 11. Voice, length and sentence rules

### Voice

- Third-person, neutral and factual.
- No first-person promises, no direct address, no hype.
- Use concrete roles, dates, numbers and properly attributed estimates.
- Use one spelling for the subject's name in headings and consistent pronouns.

### Paragraph and sentence length

- Every non-FAQ prose paragraph: **25-90 words**, target **45-70**.
- Sentences: target **12-25 words**; warning above **38**.
- FAQ answers: short and direct, typically 8-30 words, not counted toward the
  paragraph limit.
- Paragraphs end with `.`, `?` or `!`.

**Don't** pad a short paragraph with filler:

> Her net worth is huge. It is very impressive. She earns money from social media. She will update this figure soon.

**Do** add a verified fact and a dated estimate:

> Published profiles estimate her net worth at roughly $250,000 to $500,000 as of 2020. She earns from modeling projects, brand collaborations and social media work, though her exact fees are private.

## 12. Filler, repetition and placeholders

### Filler words and phrases

The validator warns (`filler`) about these words in prose:

| Type | Words or phrases | What to do |
| --- | --- | --- |
| Filler words | actually, basically, just, literally, quite, really, simply, truly, very | Delete the word or use a concrete detail. |
| Filler phrases | in fact, of course, needless to say, it is important to note, it is worth noting, it's worth noting, in many ways, at the end of the day | Delete the phrase and state the fact. |

**Don't:** She is a very famous fitness model and she is basically one of the most promising names today.
**Do:** She is a fitness model and bodybuilder with 2.9 million Instagram followers.

### Repeated sentences

**Don't** paste the same exact sentence into several sections. The validator
warns with `repeated_sentence`. Paraphrase with a different verified detail or
cut the duplicate.

### Placeholder copy

Never publish these:

| Instead of | Write |
| --- | --- |
| `Will update soon` | A verified fact, or `Private` / `Not publicly disclosed` |
| `No Data Found` | `Private` / `Not publicly disclosed`, or remove the row |
| `Unknown` in a table | `Private` / `Not publicly disclosed`, or remove the row |
| `TBD` / `TODO` | Finish the research or omit the optional row |
| `Husband: Not Yet` | `Marital Status: Private` or `Not publicly disclosed` |
| `{{PLACEHOLDER}}` / `[insert name]` | Real verified content |

The validator reports `placeholder_text` for these in prose, tables, metadata
or FAQ answers.

## 13. Images and captions

**Do** use descriptive alt text and an italic caption:

```markdown
![Jhegson Méndez in action for Orlando City](https://example.com/jhegson-mendez.jpg)
*Jhegson Méndez in action for Orlando City*
```

**Don't** use empty alt text (`![](url)`), which triggers
`image_missing_alt`. Captions are ignored for paragraph word counts.

## 14. Validator codes quick reference

| Code | Severity | Quick fix |
| --- | --- | --- |
| `missing_title` / `multiple_titles` | error | Use one H1. |
| `metadata_missing` / `metadata_empty` | error | Add the five header fields with values. |
| `metadata_date` | error | Use a full date such as `Dec 30, 2026`. |
| `missing_section` | error | Add the required H2 role. |
| `duplicate_section` | error | Keep one section per role. |
| `section_order` | error | Restore standard order; achievements/social go between career and net worth. |
| `faq_not_last` | error | Move Common Questions to the end. |
| `intro_too_few` | error | Add two intro paragraphs before the first H2. |
| `placeholder_text` | error | Replace with verified content or privacy language. |
| `table_malformed` | error | Add header and `| --- | --- |`; match column counts. |
| `missing_table` | error | Add a two-column table to the section. |
| `table_too_few_rows` | error | Add verified rows. |
| `table_empty_cell` | error | Fill or remove the row. |
| `missing_prose` | error | Add a 25-90 word prose paragraph. |
| `paragraph_word_count` | error | Target 45-70 words; allowed 25-90. |
| `missing_punctuation` | error | End the paragraph with `.`, `?` or `!`. |
| `faq_too_few` | error | Add H3 questions; 5 minimum, 6-9 recommended. |
| `faq_question_format` | error | End each FAQ heading with `?`. |
| `faq_missing_answer` | error | Add a short answer paragraph. |
| `sentence_too_long` | warning | Split sentences over 38 words. |
| `filler` | warning | Delete filler words or phrases. |
| `repeated_sentence` | warning | Cut or rewrite the duplicate. |
| `image_missing_alt` | warning | Add alt text. |
| `net_worth_unhedged` | warning | Add estimate or as-of language. |

## 15. Final review checklist

- [ ] Header has H1, standfirst and all five metadata fields with a full Updated date.
- [ ] Two intro paragraphs come before the first H2.
- [ ] All required sections exist and follow the standard order.
- [ ] Every data section has a valid table and at least one prose paragraph.
- [ ] FAQ is last with 5+ H3 questions and answers (6-9 recommended).
- [ ] Every fact, date, number and quote is verified and consistent.
- [ ] Private details are protected with privacy-safe wording.
- [ ] Net worth and other estimates are hedged and dated.
- [ ] No placeholders, filler, repeated sentences or typos remain.
- [ ] Validator output shows `Result: PASS (0 errors, 0 warnings)`.
