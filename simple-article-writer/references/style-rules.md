# Style Rules: Do and Don't

These rules apply to every prose paragraph in the article body. Titles and
headings are exempt from word counts, but should still be short and clear.
Every "After" example below is written in the required style.

## 1. The one-clause, one-idea test

A valid sentence contains **one independent clause** and **one main idea**.

Ask three questions about every sentence:

1. How many subject-verb ideas does it contain? The answer must be one.
2. Does any connector attach a second clause? If yes, split the sentence.
3. Can a busy reader understand the idea after one reading? If not, simplify it.

**Don't:** Maya opened the door and she walked into the cold room.
**Do:** Maya opened the door. She walked into the cold room.

**Don't:** The small red wooden box sits on the table.
**Do:** The box is small. It is red. It sits on the table. (Keep only the details the reader needs.)

## 2. Compound sentences: banned joins

Never join clauses with a coordinating conjunction or a semicolon.

| Join | Don't (flawed) | Do (two simple sentences) |
| --- | --- | --- |
| `and` | Maya opened the door and she walked inside. | Maya opened the door. She walked inside. |
| `but` | Liam wanted tea but the shop was closed. | Liam wanted tea. The shop was closed. |
| `or` | We can walk or we can take the bus. | We can walk. We can take the bus. |
| `so` | The rain stopped so we went outside. | The rain stopped. We went outside. |
| `yet` | She trained hard yet she lost the race. | She trained hard. She lost the race. |
| `for` | He stayed home for he felt ill. | He felt ill. He stayed home. |
| `nor` | She did not sing nor did she dance. | She did not sing. She did not dance. |
| `;` | Maya opened the door; the room was empty. | Maya opened the door. The room was empty. |

### Coordinated actions

Two actions usually need two sentences, even when they share a subject.

**Don't:** She washed the cups and dried them.
**Do:** She washed the cups. She dried them.

**Don't:** He stood up and opened the window.
**Do:** He stood up. He opened the window.

### Lists inside a sentence

**Don't:** The flag is red, white, and blue.
**Do:** The flag has red stripes. It also has white stripes. The last stripes are blue.

**Don't:** Maya packed apples, bread, cheese, and water.
**Do:** Maya packed apples. She also packed bread. She added cheese. She brought water too.

### Conservative word scanner

The validator does not guess whether a coordinator is joining clauses. It flags
`and`, `but`, `or`, `so`, `yet`, `for`, and `nor` **anywhere** in the body.
Rewrite phrases that use them:

| Don't (flagged word) | Do (rewrite) |
| --- | --- |
| care for | tend, look after |
| for example | Example: ... / start a new sentence |
| for school | to school, at school |
| bread and butter | bread with butter, or a separate sentence |
| five or six | about five, a few |
| so tired | worn out, or use a clearer verb: "She needed rest." |
| not yet | still waiting: "She is still waiting." |
| neither ... nor ... | two negative sentences |

## 3. Complex sentences: banned subordinators

Never use a subordinate clause. The validator flags these words anywhere in
the article body: `because`, `although`, `while`, `since`, `if`, `when`,
`which`, `that`, `who`, `where`, `after`, `before`, `as`, `whereas`,
`despite`, `though`.

| Subordinator | Don't (flawed) | Do (separate simple sentences) |
| --- | --- | --- |
| `because` | She stayed home because it rained. | It rained. She stayed home. |
| `although` | Although she was tired, she finished the report. | She was tired. She still finished the report. |
| `while` | He read while she cooked. | He read a book. She cooked dinner. |
| `since` | She left since the meeting ended. | The meeting ended. She left. |
| `if` | Call me if you arrive early. | You may arrive early. Call me then. |
| `when` | She smiled when she saw the dog. | She saw the dog. She smiled. |
| `which` | The book which I bought is old. | I bought a book. The book is old. |
| `that` | She said that she was ready. | She was ready. She said it. |
| `who` | The woman who lives next door is a nurse. | A woman lives next door. She is a nurse. |
| `where` | She works where the road ends. | The road ends near her office. She works there. |
| `after` | She called after she arrived. | She arrived. Then she called. |
| `before` | Wash your hands before you eat. | Wash your hands. Then eat. |
| `as` | He left as the rain started. | The rain started. He left. |
| `whereas` | Maya likes tea whereas Liam likes coffee. | Maya likes tea. Liam likes coffee. |
| `despite` | Despite the cold, they walked. | The weather was cold. They walked anyway. |
| `though` | She went out though she was tired. | She was tired. She went out. |

### Common phrases the scanner also flags

The scanner cannot tell a clause from a preposition. Rewrite the whole phrase.

| Don't (contains banned word) | Do (rewrite) |
| --- | --- |
| after lunch | later that day / at 1 p.m. |
| before noon | ahead of noon / earlier than noon |
| since 2020 | from 2020 to now |
| as a teacher | She teaches at a school. |
| as well | too |
| that book | this book / the book |
| when young | at a young age |
| where she lives | in her city / at her home |
| for example | Example: ... / start a new sentence |

## 4. Clean phrasing

### Commas: one at most, zero preferred

**Don't:** Maya packed apples, bread, cheese, water.
**Do:** Maya packed apples. She also packed bread. She added cheese. She brought water too.

**Don't:** The room was small, dark, cold.
**Do:** The room was small. It was dark. It was cold.

One comma can introduce a short phrase:

**Do:** At noon, Maya walked home.
**Do:** On Tuesday, the team met in the hall.

Do not add a second comma. Split the sentence or remove the phrase.

### Participial phrases: no `-ing` or `-ed` attachments

**Don't:** Walking to work, Maya called her sister.
**Do:** Maya walked to work. She called her sister.

**Don't:** The team finished the report, checking every number.
**Do:** The team finished the report. They checked every number.

**Don't:** The report, written in a hurry, had a mistake.
**Do:** Someone wrote the report in a hurry. It had a mistake.

**Don't:** Having finished lunch, Liam went home.
**Do:** Liam finished lunch. He went home.

**Don't:** Excited by the news, the crowd cheered.
**Do:** The crowd heard the news. They cheered.

The validator flags these obvious patterns:

- A sentence that opens with an `-ing` or `-ed` word plus an early comma.
- A comma followed by a word ending in `-ing` or `-ed`.
- A comma followed by an irregular participle such as `written`, `built`, `made`, or `taken`.

### Stacked modifiers: one clear modifier

**Don't:** The tall dark wooden cabinet stands in the hall.
**Do:** The cabinet is tall. It is made of dark wood. It stands in the hall.

**Don't:** She gave a quick nervous little smile.
**Do:** She smiled fast. Her smile looked nervous.

**Don't:** It was a bright warm sunny morning.
**Do:** The morning was bright. The air was warm.

## 5. Easy vocabulary and filler

### Choose short, everyday words

- Prefer `use` to `utilize`, `about` to `approximately`, `show` to `demonstrate`, `start` to `commence`, `help` to `facilitate`, `buy` to `purchase`, and `enough` to `sufficient`.
- Keep necessary names, places, and technical terms. Explain a technical term in the next simple sentence.
- Use the validator's `--allow-term TERM` option only for an essential term you have explained. It exempts vocabulary warnings only; it never exempts connectors.
- See `references/word-choice-guide.md` for the full table.

The validator warns about any lowercase word with 12 or more letters or four or
more estimated syllables. Titles, proper names, and sentence-initial words are
exempt from that heuristic. Treat every warning as a prompt to simplify.

### Cut filler

The validator warns about these words and phrases:

| Type | Words or phrases | Rewrite idea |
| --- | --- | --- |
| Filler words | actually, basically, just, literally, quite, rather, really, simply, truly, very | Delete it, or use a stronger verb or a concrete number. |
| Filler phrases | in fact, of course, needless to say, it is important to note, it is worth noting, in many ways, at the end of the day | Delete the phrase and state the fact. |

**Don't:** The plan is very good and it is important to note that it really helps.
**Do:** The plan is good. It helps people save time.

**Don't:** This is actually a very useful tool.
**Do:** This tool saves an hour each day.

## 6. Paragraph length: 45-60 words

Every body paragraph must contain **45 to 60 words**, inclusive. Aim for
**52 words**. The validator reports one error for every paragraph outside the
range.

### When a paragraph is too short

- Add a verified fact from the Fact Bank.
- Add one concrete detail or number you already verified.
- Merge the paragraph with a closely related paragraph.

**Don't pad:**
> Honeybees are very important. They are really great insects. Many people like them a lot.

**Do add substance:**
> Almond farms need bees every spring. Apple farms need them too.

### When a paragraph is too long

- Cut repeated ideas and vague words.
- Remove a side detail that does not serve the paragraph's one subtopic.
- Split at a natural subtopic change when both sides can reach 45 words with real facts.
- Move one complete fact to a neighboring paragraph when the logic stays clear.

**Don't shave to fragments:**
> Bees help farms. Farms grow food. Food is good.

**Do keep complete ideas:**
> Honeybees help many farms grow food. They carry pollen from plant to plant.

### How words are counted

- A contraction such as `don't` counts as one word.
- A hyphenated term such as `long-term` counts as one word.
- A number such as `1903` counts as one word.
- Markdown symbols do not count.
- Headings, list items, tables, images, code fences, and HTML comments are skipped.
- Only prose paragraphs are checked as body paragraphs.

## 7. Sentence length

- Target **6-14 words** per sentence.
- The validator warns above **18 words** (`sentence_too_long`).
- The validator warns below **3 words** (`sentence_too_short`) because tiny sentences are often fragments.
- All sentences must end with `.`, `?`, or `!` or they receive a `missing_punctuation` error.

**Don't:** The company opened a new office in the city center on Monday morning after months of planning and hard work. (20 words)
**Do:** The company opened a new office. It is in the city center. The office opened on Monday.

## 8. Validator error and warning codes

| Code | Severity | Meaning | Fix |
| --- | --- | --- | --- |
| `paragraph_word_count` | error | Paragraph is under 45 or over 60 words. | Rewrite to 45-60 words without filler. |
| `semicolon` | error | Semicolon found. | Split into separate simple sentences. |
| `compound_conjunction` | error | One of the seven coordinators appears. | Split or rewrite without the coordinator. |
| `subordinator` | error | One of the sixteen subordinating words appears. | Split into separate simple sentences. |
| `multiple_commas` | error | Sentence has more than one comma. | Split or remove commas. |
| `participial_phrase` | error | Obvious `-ing` or `-ed` participial pattern. | Make a new sentence with a clear subject. |
| `missing_punctuation` | error | Sentence lacks a final `.`, `?`, or `!`. | Add the correct final mark. |
| `sentence_too_long` | warning | More than 18 words. | Split the sentence. |
| `sentence_too_short` | warning | Fewer than 3 words. | Check for a fragment. |
| `hard_word` | warning | 12+ letters or 4+ estimated syllables. | Use an easier word or allow an explained term. |
| `filler` | warning | Filler word or phrase found. | Delete it. |
| `stacked_modifiers` | warning | Three modifier-like words in a row. | Keep one modifier. |
| `repeated_sentence` | warning | Exact sentence repeated. | Cut the padding or add a real fact. |
| `no_paragraphs` | error | No prose body was found. | Add at least one body paragraph. |

## 9. Final review checklist

- [ ] Each sentence makes one point and has one subject-verb idea.
- [ ] No banned coordinator or subordinator appears in the body.
- [ ] No semicolons, no sentence has more than one comma, and no participial phrase remains.
- [ ] Every word is familiar to a general reader.
- [ ] No filler or repeated sentence remains.
- [ ] Every body paragraph has 45-60 words and reaches the target without padding.
- [ ] Validator output shows `Result: PASS (0 errors, 0 warnings)`.
