# Profile Planning Guide

Use these private planning tables before drafting. They turn research into a
complete Personage-style profile with verified tables, readable prose and a
required FAQ. Planning notes never appear in the finished article.

## 1. Research log

| Item | Notes |
| --- | --- |
| Subject | |
| Desk | The Personage Editorial (or user-supplied desk) |
| Update date | Full date, for example Dec 30, 2026 |
| Reader | General adult readers |
| Angle | Why this person matters now |
| Sources checked | Source name, link or citation, publication date, date accessed |
| Sensitive limits | Private details to avoid or phrase carefully |

Research rules:

- Prefer official sites, league or club records, verified social accounts,
  reputable news reporting and established statistics databases.
- Cross-check birth date, age, height, career moves, awards, follower counts and
  financial figures across at least two reliable sources when possible.
- Record the publication or access date for every time-sensitive number.
- Label estimates, reports and allegations clearly. Never turn an estimate into
  a fact or an allegation into a conviction.
- Do not fill a gap with a guess. If a detail is private, unverified or
  unknown, plan a privacy-safe phrase or omit the optional row.

## 2. Fact Bank

Write one atomic claim per row. Split rows that combine two claims. Mark
uncertain facts `UNVERIFIED` and keep them out of the article.

| ID | Section role | Atomic fact | Source | Date checked | Status |
| --- | --- | --- | --- | --- | --- |
| F1 | bio | | | | Verified |
| F2 | bio | | | | Verified |
| F3 | age | | | | Verified |
| F4 | physical | | | | Verified |
| F5 | relationship | | | | Verified |
| F6 | education | | | | Verified |
| F7 | career | | | | Verified |
| F8 | net worth | | | | Verified |

Suggested coverage before drafting:

| Section role | Useful facts to collect |
| --- | --- |
| bio | Full name, nickname, birth date, birthplace, nationality, profession/position, current club/company, known for |
| age | Birth date, age as of a named month/year, birthplace, hometown, zodiac sign, note on outdated figures |
| physical | Height in metric and imperial, weight, preferred foot or build, position/profession, public physical details |
| relationship | Marital status, public partner/spouse if reliably sourced, public family details, residence if public |
| education | School, college, football academy, training path, youth teams, graduation or debut milestone |
| career | Early roles, breakthrough, clubs/companies, transfer or job moves, current role, documented controversy |
| achievements | Awards, honours, records, titles, caps/goals, major tournaments, key milestones |
| social | Platform, handle, follower count with date, display name, content focus, agency if public |
| net worth | Estimated net worth with year, verified salary/contract/earnings, valuations, income streams, source note |
| faq | Short answers to who, age, birthplace, relationship status, net worth, career/clubs, achievements and social handle |

## 3. Section plan

Map facts to the required structure. Every data section needs at least one
table row set and one prose paragraph. Use valid GFM two-column tables.

| Order | Section role | Required? | Planned heading | Fact IDs | Table rows planned | Prose target | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Header | Yes | `# {Name}` + standfirst | F1, F2 | - | 1 line | Planned |
| 2 | Metadata | Yes | Blockquote | F1-F4, net worth | 5 fields | - | Planned |
| 3 | Intro | Yes | No heading | F1-F4 | - | 2 x 45-70 words | Planned |
| 4 | bio | Yes | `{Name} Short Bio` | | 4-8 | 45-70 words | Planned |
| 5 | age | Yes | `How old is {Name}?` | | 4-6 | 45-70 words | Planned |
| 6 | physical | Yes | `{Name} Height and Physical Description` | | 4-6 | 45-70 words | Planned |
| 7 | relationship | Yes | `{Name} Relationship and Marital Status` | | 3-5 | 45-70 words | Planned |
| 8 | education | Yes | `{Name} Educational Background` | | 4-6 | 45-70 words | Planned |
| 9 | career | Yes | `{Name} Professional Life and Controversy` | | 4-8 | 1-2 x 45-70 words | Planned |
| 10 | achievements | Optional | `{Name} Career Achievements` | | 3-6 | 45-70 words | Planned |
| 11 | social | Optional | `{Name} Social Media` | | 1-4 | 45-70 words | Planned |
| 12 | networth | Yes | `{Name} Net Worth and Salary Information` | | 4-8 | 1-2 x 45-70 words | Planned |
| 13 | faq | Yes, last | `Common Questions About {Name}` | | - | 6-9 x 1-3 sentences | Planned |

Planning rules:

- If a section has fewer than three solid facts, research more before drafting.
- The bio section can support extra rows such as nickname, known for, current
  club/company, position, nationality and birth details.
- If formal education is private, use football academy, training path, youth
  teams or debut facts instead of dropping the section.
- Keep optional achievements and social media between career and net worth.
- Plan one or two privacy-safe lines when relationship or family details are
  not public. Never leave a required section blank.
- Keep the FAQ last. Plan 6-9 questions; 5 is the hard minimum.

## 4. Net worth evidence matrix

Net worth is the most sensitive section. Separate verified facts from
estimates before writing a single number.

| Item | Value | Status (verified / estimate / reported / private) | Source | As-of date |
| --- | --- | --- | --- | --- |
| Estimated net worth | | | | |
| Contract salary | | | | |
| Career earnings | | | | |
| Business / brand income | | | | |
| Market or transfer valuation | | | | |
| Property or assets | | | | |

Writing rules for the section:

- Lead with a clearly hedged estimate, for example: "Estimated net worth is
  about $3 million in 2026."
- Name what is verified separately from what is estimated.
- When sources disagree, state both: "Transfermarkt values him around
  EUR 900,000, while FotMob lists EUR 430,000."
- Do not sum unrelated figures into a precise total. Keep it an editorial
  estimate and say so.
- Use `approx.`, `estimated`, `about`, `reported`, `roughly` or `as of` in the
  section so the validator's `net_worth_unhedged` warning does not fire.

## 5. FAQ planner

| # | Question | Answer (1-3 sentences) | Fact IDs |
| --- | --- | --- | --- |
| 1 | Who is {Name}? | | |
| 2 | How old is {Name}? | | |
| 3 | Where was {Name} born? | | |
| 4 | Is {Name} married? | | |
| 5 | What is {Name}'s net worth? | | |
| 6 | Which clubs/companies has {Name} worked with? | | |
| 7 | What are {Name}'s biggest achievements? | | |
| 8 | What is {Name}'s Instagram handle? | | |

FAQ rules:

- Use `###` question headings that end with `?`.
- Put each answer in its own paragraph directly below the heading.
- Keep answers to 1-3 direct sentences; 8-30 words is typical.
- Every answer must match the facts in the body and tables.
- For private matters, answer with a privacy-safe line, for example: "He keeps
  his romantic life private; older profiles listed him as single."

## 6. Drafting checklist

Before running the validator, confirm:

- [ ] The metadata blockquote has From the desk, Born, Age, Net worth and a full Updated date.
- [ ] Two intro paragraphs sit between the metadata and the first H2.
- [ ] All eight required section roles are present and in order.
- [ ] Achievements and social media, when present, sit between career and net worth.
- [ ] Every data section has a valid two-column table and at least one prose paragraph.
- [ ] Every prose paragraph is 25-90 words; target 45-70 words.
- [ ] No placeholders, weak table cells, empty cells, filler or duplicate sentences remain.
- [ ] Net worth, ages and follower counts are dated and hedged.
- [ ] Common Questions is the final section with 6-9 H3 questions and short answers.
- [ ] Run `python3 scripts/validator.py draft.md` and fix until it reports `PASS (0 errors, 0 warnings)`.
