# Standards

This directory contains the shared standards that make 8 students write like one
professional engineering team.

If the `teams/` directories are where requirements are written, `standards/` is where
the rules for writing them live.

## What This Folder Is For

Use these files to keep requirements:

- vendor-neutral
- consistent in tone and terminology
- measurable and testable
- aligned to one template and one quality bar

## Read These in This Order

1. [writing-style-guide.md](./writing-style-guide.md)
2. [requirement-template.md](./requirement-template.md)
3. [glossary.md](./glossary.md)
4. [llm-prompts.md](./llm-prompts.md)
5. [quality-gate-prompt.md](./quality-gate-prompt.md)

Use the JSON and LaTeX files only if you specifically need those formats.

## File Guide

| File | Purpose |
|------|---------|
| [writing-style-guide.md](./writing-style-guide.md) | Defines tone, terminology, RFC 2119 usage, and writing rules |
| [requirement-template.md](./requirement-template.md) | The standard Markdown template for all requirement files |
| [glossary.md](./glossary.md) | Canonical terms students should use consistently |
| [llm-prompts.md](./llm-prompts.md) | Example prompts for drafting, reviewing, and refining requirements with LLMs |
| [quality-gate-prompt.md](./quality-gate-prompt.md) | Strict pre-check-in review prompt for LLM-assisted quality control |
| [requirement-template.json](./requirement-template.json) | JSON version of the requirement template |
| [requirement-schema.json](./requirement-schema.json) | Schema describing the expected JSON requirement structure |
| [requirement-template.tex](./requirement-template.tex) | LaTeX version of the requirement template |

## How Students Should Use These Standards

1. Read the style guide before drafting anything
2. Copy the Markdown template into the correct team/category directory
3. Use the glossary when choosing terminology
4. Use the LLM prompts only after you understand the template and category context
5. Use the quality gate prompt before committing

## Important Principle

Do not create your own alternate template or writing rules inside a team directory.
If the class needs to improve the standard, improve it here so everyone benefits from
the same update.
