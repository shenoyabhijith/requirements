# Why Claude Code?

This project uses **Claude Code** as the primary AI assistant for writing
requirements. It is not just a chatbot — it is a terminal-based tool that reads
your repository, understands the project rules, and executes structured workflows
through custom slash commands.

## What Makes It Different from a Web Chat

When you use Claude.ai, ChatGPT, or Gemini in a browser, you must manually
copy-paste every piece of context (template, style guide, glossary, category README,
existing requirements, research files) into the chat window. If you forget a file,
the output drifts. If the chat gets long, the model forgets earlier context.

Claude Code solves this because it:

- **Reads your local files directly** — no copy-pasting context
- **Reads CLAUDE.md on startup** — it already knows vendor neutrality rules, RFC 2119
  requirements, the quality gate checklist, and the directory structure
- **Runs scripts** — it can execute the validation and build scripts and fix issues
  automatically
- **Writes files** — it saves requirements directly to the correct path
- **Uses Git** — it can commit and push your work from the terminal

## The Three Slash Commands

The project has three custom skills (stored in `.claude/commands/`) that automate
the research-write-validate cycle. Each one reads all relevant context automatically.

### /research-category

```text
/research-category <team> <category-directory>
```

**What it does:**

1. Reads the category README, template, style guide, and glossary
2. Reads all existing requirements in the category
3. Reads all linked research topic files
4. Compares suggested topics against what already exists
5. Identifies gaps and suggests 3-5 new requirements
6. Provides a ready-to-use `/write-requirement` command for each suggestion

**When to use it:** At the start of a work session, to decide what to write next.

**Example:**

```text
/research-category training 08-congestion-management
```

### /write-requirement

```text
/write-requirement <team> <category-directory> <REQ-ID> "<topic description>"
```

**What it does:**

1. Reads all context files (template, style guide, glossary, category README)
2. Reads existing requirements to avoid duplication and find dependencies
3. Reads related research topic files
4. Checks that the REQ-ID is not already taken
5. Drafts the requirement following the template exactly, with one RFC 2119
   keyword, measurable thresholds, and vendor-neutral language
6. Writes the file to the correct directory
7. Shows a summary and suggests the validation command

**When to use it:** After researching a category, to draft a new requirement.

**Example:**

```text
/write-requirement training 08-congestion-management REQ-TRN-CG-003 "PFC watchdog timer threshold"
```

### /validate-requirement

```text
/validate-requirement <path-to-requirement-file>
```

**What it does:**

1. Reads the requirement file
2. Runs `python3 scripts/validate-requirement.py` on it
3. Evaluates the requirement against the full quality gate (template structure,
   RFC 2119 language, vendor neutrality, atomicity, measurability, testability,
   rationale quality, terminology, dependencies, references, completeness)
4. Reports PASS/WARN/FAIL for each criterion
5. Automatically fixes any FAIL items and re-validates
6. Runs the full package validation to confirm no cross-file issues

**When to use it:** After writing or editing a requirement, before committing.

**Example:**

```text
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-003.md
```

## The Research-Write-Validate Cycle

The three commands form a repeatable cycle:

```text
/research-category  →  pick a gap  →  /write-requirement  →  review  →  /validate-requirement  →  commit
```

This cycle matters because:

- **Research first** prevents duplicate requirements and ensures you build on what
  already exists rather than working in isolation
- **Structured writing** produces requirements that follow the template, use correct
  terminology, and include measurable thresholds — all enforced by the skill
- **Validation before commit** catches problems before they reach the shared
  repository, keeping the package clean for everyone

A single cycle takes roughly 5-10 minutes. In one work session, a student can
produce 3-6 validated requirements.

## Why Consistency Matters

This project has 8 students writing 120-200 requirements across 40 category
directories. Without a consistent process:

- Templates get filled in differently by each student
- Terminology drifts (some say "server," others say "GPU compute node")
- Quality varies (some requirements have thresholds, others are vague)
- Duplicate or contradictory requirements appear across categories
- The final package reads like 8 separate documents instead of one

The slash commands enforce the same process for every student, every requirement,
every time. The result is a package that reads like it was written by one team.

## What Claude Code Cannot Do for You

Claude Code is a drafting and validation assistant. It does not replace your
engineering judgment. You still need to:

- **Decide what to require** — the research command suggests topics, but you pick
  which ones matter for your category
- **Set thresholds** — Claude proposes numbers based on research, but you decide
  whether 5 microseconds or 10 microseconds is the right target
- **Review for correctness** — always read the output before accepting it
- **Verify references** — do not accept a standard citation without confirming it
  exists and says what the requirement claims
- **Understand the rationale** — if you cannot explain why a requirement matters in
  a vendor Q&A, it needs more work

## How Skills Work

The slash commands are powered by markdown files in `.claude/commands/`:

| File | Command |
|------|---------|
| `.claude/commands/research-category.md` | `/research-category` |
| `.claude/commands/write-requirement.md` | `/write-requirement` |
| `.claude/commands/validate-requirement.md` | `/validate-requirement` |

These are checked into the repository. Any student can read them to understand
exactly what each command does, and the instructor can update them to change the
workflow for everyone.

## Getting Started

1. Install Claude Code — see [CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md)
2. Learn the full workflow — see [LLM-WORKFLOW.md](./LLM-WORKFLOW.md)
3. Start with `/research-category` to see what your categories need
