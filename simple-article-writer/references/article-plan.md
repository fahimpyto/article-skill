# Article Planning Guide

Use these three private planning tables before drafting. They turn research
into accurate, simple sentences that fit 45-60 word paragraphs. Planning notes
stay out of the final article.

## 1. Research and Fact Bank

### Research log

| Item | Notes |
| --- | --- |
| Topic | |
| Reader | |
| Purpose | |
| Angle | One clear focus for the whole article |
| Target length | ____ body paragraphs |
| Sources checked | Source name, URL or citation, date accessed |

### Fact Bank

Write one atomic idea per row. Split any row that contains two claims. Mark
uncertain facts `UNVERIFIED` and leave them out of the article.

| ID | Atomic fact (one idea) | Source | Status |
| --- | --- | --- | --- |
| F1 | | | Verified |
| F2 | | | Verified |
| F3 | | | Verified |
| F4 | | | Verified |
| F5 | | | Verified |
| F6 | | | Verified |

Quality checks for the Fact Bank:

- Each row has exactly one claim, number, or event.
- Each row has a source tag. Never write "common knowledge" unless it is truly basic and uncontested.
- No row contains an opinion disguised as a fact. Label analysis as analysis.
- Every name, date, number, and quote is checked against the source.
- You have enough facts for 5-8 rows per planned paragraph, with a few spares.

## 2. Paragraph Map

Give each paragraph one small subtopic. Group facts that belong together and
order the groups logically. Target 52 words per paragraph; allowed range is
45-60 words.

| Paragraph | Subtopic | Fact IDs | Planned sentences | Target words | Status |
| --- | --- | --- | --- | --- | --- |
| P1 | | F1, F2, F3, F4, F5 | | 52 | Planned |
| P2 | | F6, F7, F8, F9, F10 | | 52 | Planned |
| P3 | | | | 52 | Planned |

Planning rules:

- One paragraph = one small subtopic. Do not mix two unrelated ideas.
- Order paragraphs by time, logic, or importance. Keep that order clear to a reader who skims the headings.
- Estimate words before writing: 5-8 simple sentences of 6-12 words usually fit 45-60 words.
- If a paragraph has fewer than five solid facts, research more or merge it with a related paragraph.
- If a group has too many facts, move the extras to a spare list. Do not squeeze them in.
- Never plan filler, repeated claims, or invented detail to reach the word count.

## 3. Sentence Bank

Convert each fact into one standalone simple sentence. A sentence is ready only
when it has one subject-verb idea, easy words, and no banned connectives.

| Sentence ID | Source fact | Simple sentence | Words | One idea? | Banned words? | Comma count |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | F1 | | | Yes | No | 0 |
| S2 | F2 | | | Yes | No | 0 |
| S3 | F3 | | | Yes | No | 0 |
| S4 | F4 | | | Yes | No | 0 |

Rules for each sentence:

- Target 6-14 words. Never exceed 18 words. Avoid sentences under 3 words.
- Start with a clear subject and a clear verb: "Workers build the hive."
- One idea per sentence. Two actions usually need two sentences.
- Replace hard words. Use `references/word-choice-guide.md`.
- Do not use `and`, `but`, `or`, `so`, `yet`, `for`, `nor`, or any semicolon.
- Do not use `because`, `although`, `while`, `since`, `if`, `when`, `which`, `that`, `who`, `where`, `after`, `before`, `as`, `whereas`, `despite`, or `though` anywhere in a sentence.
- Avoid `-ing` or `-ed` phrases at the start, middle, or end of a sentence unless the word is the main verb or a necessary adjective.
- Keep at most one comma; zero is better.
- Read each sentence alone. It should still make sense without the previous sentence.

### Sentence total check

| Paragraph | Sentence IDs | Sum of words | In 45-60 range? |
| --- | --- | --- | --- |
| P1 | S1-S8 | | |
| P2 | S9-S17 | | |

If the sum is under 45, return to the Fact Bank for one more real detail. If
the sum is over 60, cut a weak or repeated sentence or move a complete fact to
the next paragraph. Never pad.

## 4. Worked micro-example

Topic: honeybees. Private facts and their simple sentences:

| ID | Atomic fact | Simple sentence | Words |
| --- | --- | --- | --- |
| F1 | Honeybees live in large groups. | Honeybees live together in large groups. | 6 |
| F2 | These groups are called colonies. | People often call these groups colonies. | 6 |
| F3 | One queen lays all the eggs. | One queen lays all the eggs. | 6 |
| F4 | Worker bees tend the eggs. | Many worker bees tend all those eggs. | 7 |
| F5 | Workers build the wax hive. | Workers also build the wax hive. | 6 |
| F6 | Bees collect nectar from flowers. | They gather sweet nectar from bright flowers. | 7 |
| F7 | Bees turn nectar into honey. | They turn the nectar into golden honey. | 7 |
| F8 | Bees store honey in the hive. | They store this honey inside the hive. | 7 |

Total: 52 words. See `examples/good-example.md` for the assembled paragraph.

## 5. Handoff to drafting

Before drafting, confirm:

- [ ] Every planned sentence maps to a verified fact.
- [ ] Every paragraph's sentence words total 45-60.
- [ ] No banned word appears in the Sentence Bank.
- [ ] No sentence needs a second clause to make sense.
- [ ] The order tells a clear story from first paragraph to last.

Then assemble the sentences into `draft.md` under clear headings and run the
Python validator.
