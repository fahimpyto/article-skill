# article-skill

Reusable AI agent skills for practical writing workflows.

## Included skill: simple-article-writer (v2.0)

`simple-article-writer/` is a complete agent skill package for writing polished
**Personage-style biography and net-worth profile articles**. Every profile has
a metadata header, two intro paragraphs, quick-fact tables for bio, age,
height, relationships, education, career, achievements, social media and net
worth, plus a required Common Questions FAQ as the final section. A
zero-dependency Python validator gates delivery at 0 errors and 0 warnings.

The folder keeps its original name for compatibility; version 2.0 writes
structured personage profiles instead of one-clause simple paragraphs.

### Quick start

```bash
cd simple-article-writer
python3 -m unittest discover -s tests -v
python3 scripts/validator.py examples/good-example.md
python3 scripts/validator.py examples/bad-example.md
```

- Package guide: [`simple-article-writer/README.md`](simple-article-writer/README.md)
- Agent instructions: [`simple-article-writer/SKILL.md`](simple-article-writer/SKILL.md)
- Standalone prompt: [`simple-article-writer/prompts/generic-agent-prompt.md`](simple-article-writer/prompts/generic-agent-prompt.md)
- Passing model profile: [`simple-article-writer/examples/good-example.md`](simple-article-writer/examples/good-example.md)

### Package contents

```text
simple-article-writer/
|-- SKILL.md
|-- skill.yaml
|-- README.md
|-- references/
|   |-- article-plan.md
|   |-- style-rules.md
|   `-- word-choice-guide.md
|-- templates/
|   `-- article-template.md
|-- examples/
|   |-- good-example.md
|   `-- bad-example.md
|-- prompts/
|   `-- generic-agent-prompt.md
|-- scripts/
|   `-- validator.py
`-- tests/
    `-- test_validator.py
```

## Other folders

- `simple_sentence_writer/` contains the earlier one-clause simple-sentence
  writing skill.
