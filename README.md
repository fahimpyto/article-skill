# article-skill

Reusable AI agent skills for practical writing workflows.

## Included skill: simple-article-writer

`simple-article-writer/` is a complete agent skill package for writing clear,
easy-to-read articles on any topic. It enforces one-clause simple sentences,
everyday words, no compound or complex sentences, and body paragraphs of
strictly 45-60 words without filler. A zero-dependency Python validator gates
delivery at 0 errors and 0 warnings.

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
