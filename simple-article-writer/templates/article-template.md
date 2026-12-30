<!--
simple-article-writer | blank draft template

How to use:
1. Fill in the title and each body paragraph. Delete unused blocks.
2. Keep every body paragraph at 45-60 words. Aim for 52.
3. Keep every sentence to one independent clause and one main idea.
4. Remove every banned coordinator and subordinator before validating.
5. Validate from the skill folder:
   python3 scripts/validator.py path/to/draft.md
6. Fix and re-validate until the result is PASS (0 errors, 0 warnings).

Private planning notes belong outside this file. Headings do not count toward
paragraph word counts. Lists and tables are ignored, so write the body as
prose paragraphs.
-->

# {{TITLE}}

<!-- Paragraph 1 | Subtopic: {{SUBTopic 1}} | Target: 52 words (allowed 45-60) -->
{{PARAGRAPH_1}}

<!-- Paragraph 2 | Subtopic: {{SUBTopic 2}} | Target: 52 words (allowed 45-60) -->
{{PARAGRAPH_2}}

<!-- Optional: add or remove paragraph blocks. Each body paragraph must be 45-60 words. -->

<!--
Optional section heading format:
## {{SHORT CLEAR HEADING}}
Place it on its own line above its body paragraph. Do not count heading words
as part of the paragraph.
-->

<!--
Final check:
- [ ] Every body sentence has one main idea and one clause.
- [ ] No banned coordinator or subordinator words remain in the body.
- [ ] No semicolons; at most one comma per sentence; no participial phrases.
- [ ] Every body paragraph has 45-60 words without filler.
- [ ] Validator result: PASS (0 errors, 0 warnings).
-->
