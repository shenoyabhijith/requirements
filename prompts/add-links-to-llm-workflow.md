# Prompt: Add Markdown Links to LLM-WORKFLOW.md

Paste everything below the line into a fresh Claude Code session opened in this repository's root directory.

---

Read `guides/LLM-WORKFLOW.md` completely. It references many repository files using backtick-quoted paths like `` `standards/llm-prompts.md` `` but most of these are plain text, not clickable markdown links.

Convert every backtick-quoted file path that refers to a real file in this repository into a proper markdown link. Use relative paths from the `guides/` directory (since LLM-WORKFLOW.md lives in `guides/`).

**Rules:**

1. Only convert references to real files. Do not link paths that are user-specific examples inside code blocks (e.g., `teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md` inside a ```bash or ```text fenced block should stay as-is).

2. Do convert file references in prose paragraphs, bullet lists, and table cells that are outside of fenced code blocks.

3. Use the format: `[standards/llm-prompts.md](../standards/llm-prompts.md)` — keep the display text as the path so students still see the file location.

4. For generic template paths like `` `teams/<team>/<category>/README.md` `` or `` `research/blueprints/<vendor>/README.md` ``, leave them as backtick-quoted text since they are not specific files.

5. Do not change any wording, structure, or content. Only convert plain backtick paths into links.

6. Also handle references like `` `CLAUDE.md` `` and `` `AGENTS.md` `` which are at the repo root (link as `../CLAUDE.md` and `../AGENTS.md`).

**Files you should confirm exist before linking** (use Glob to verify):

- `standards/llm-prompts.md`
- `standards/quality-gate-prompt.md`
- `standards/requirement-template.md`
- `standards/writing-style-guide.md`
- `standards/glossary.md`
- `research/topics/lossless-ethernet.md`
- `CLAUDE.md`
- `AGENTS.md`

After editing, run `git diff guides/LLM-WORKFLOW.md` to verify the changes look correct, then commit with:

```
Add markdown links to all file references in LLM-WORKFLOW.md
```

Do NOT push unless I ask.
