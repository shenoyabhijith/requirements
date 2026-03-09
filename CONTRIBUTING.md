# Contributing to the AI Datacenter Network Requirements Package

This document is the **repeatable contribution workflow** for this repository.

Use `CONTRIBUTING.md` during normal work sessions after you have already completed
the one-time orientation in [guides/ONBOARDING.md](./guides/ONBOARDING.md).

If `ONBOARDING.md` answers:

- What is this project?
- How is the repository organized?
- What do I need to set up on day one?

Then `CONTRIBUTING.md` answers:

- What exact steps do I follow each time I work?
- What do I validate before commit?
- How do I avoid conflicts on `main`?
- What is the standard check-in process?

## When To Use This Guide

Come back to this file whenever you:

- start a new work session
- create a new requirement
- update an existing requirement
- prepare to validate, commit, or push
- need to confirm the team’s standard workflow

## Read Once Before Your First Requirement

Read these documents in order:

1. [guides/ONBOARDING.md](./guides/ONBOARDING.md)
2. [guides/GIT-QUICKSTART.md](./guides/GIT-QUICKSTART.md)
3. [standards/writing-style-guide.md](./standards/writing-style-guide.md)
4. [standards/requirement-template.md](./standards/requirement-template.md)
5. [guides/LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md)
6. [guides/CATEGORY-ASSIGNMENTS.md](./guides/CATEGORY-ASSIGNMENTS.md)
7. [guides/CROSS-TEAM-COORDINATION.md](./guides/CROSS-TEAM-COORDINATION.md)

After you have read those once, this file becomes the main workflow document you
should follow repeatedly.

## Operating Model

These rules are critical to keeping 8 authors productive on a single shared branch.
If the team ignores them, you will create avoidable merge conflicts, duplicate work,
and uncertainty about who owns which technical decisions.

- Everyone works directly on `main`
  This is the repository's intended workflow, so students must pull often and keep changes small.
- Each student owns specific category directories
  Directory ownership is the main conflict-avoidance mechanism in this project.
- One requirement lives in one file
  This keeps requirements atomic, reviewable, and easy to validate.
- Students do not edit another student's requirement file without coordinating first
  Uncoordinated edits break ownership boundaries and are the fastest way to create rework and merge conflicts.
- Shared guidance documents may be edited by anyone, but pull first and commit small
  Shared docs are the most likely place for collisions, so they require extra discipline.

## Standard Contribution Workflow

This is the checklist to follow during normal repository work:

1. `git pull`
2. Confirm you are working only in your assigned category directories
3. Review nearby requirements to avoid duplication
4. Read the relevant research brief or vendor blueprint summary
5. Copy `standards/requirement-template.md` into the correct team/category directory
6. Draft or refine the requirement
7. Run the LLM review workflow if you are using AI assistance
8. Run `python3 scripts/validate-requirement.py <file>`
9. Run `python3 scripts/build-package.py --validate-only`
10. Stage only your intended files
11. Commit with a descriptive message
12. `git push`

## Required Checks Before Every Commit

- Template sections are complete
- REQ-ID, filename, team, and category all match
- Requirement statement is vendor-neutral
- Requirement statement uses RFC 2119 language
- Technical parameters include quantitative thresholds and units
- Compliance criteria are testable
- Dependencies and references are populated or explicitly marked `None`
- Placeholder text has been removed
- The validator passes

## Commit Message Pattern

Prefer short messages that describe the concrete change:

- `Add training QoS latency class requirement`
- `Refine inferencing telemetry retention requirement`
- `Fix placeholder text in REQ-INF-SF-001`
- `Update onboarding and contribution workflow`

## Directory Ownership Rules

- Put new requirements only in your team directory
- Keep category-level README guidance files in place
- Do not rename existing directories
- Do not create alternate templates in team folders
- Do not place draft notes inside `teams/` unless they are actual requirement files or category README files

## Using LLMs Responsibly

- Give the model the template, category, team, and technical context
- Ask the model to cite which standards or research sources informed the draft
- Do not let the model invent vendor claims, measurements, or standards references
- Always review and edit the output yourself
- Always run the validator before commit

## When You Need Cross-Team Input

Coordinate before committing changes that affect:

- topology assumptions
- shared physical plant or optics
- redundancy or failure domains
- external connectivity
- acceptance test methods

Use `guides/CROSS-TEAM-COORDINATION.md` for the expected handoff process.

## Validation and Build Pipeline

The publishing workflow has two levels:

**Per-file validation** catches issues in a single requirement. Run this before
every commit:

```bash
python3 scripts/validate-requirement.py <file>
```

**Package-level validation** catches cross-file issues — duplicate REQ-IDs,
dangling dependency references, and category-wide inconsistencies. Run this
before pushing or at key milestones:

```bash
python3 scripts/build-package.py --validate-only
```

**Building the package** generates the consolidated deliverable in `output/`:

```bash
python3 scripts/build-package.py
```

This produces three artifacts:

| File | Purpose |
|------|---------|
| `output/requirements-package.md` | Readable Markdown package with table of contents |
| `output/requirements-package.tex` | LaTeX source for print-ready PDF ([compile instructions](guides/LATEX-PDF-SETUP.md)) |
| `output/requirements-index.json` | Machine-readable index of all requirements |

The `output/` directory is gitignored — each student builds locally to verify
their work. See [scripts/README.md](scripts/README.md) for full script
documentation.

## Recommended Shortcuts

```bash
make validate FILE=teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md
make check       # validate all requirements
make build       # generate full package
make build-md    # Markdown output only
make build-tex   # LaTeX output only
make pdf         # build .tex and compile to PDF
make progress    # show coverage dashboard
make clean       # delete output/
```

## If Something Goes Wrong

- If `git push` is rejected, run `git pull --rebase`, resolve any conflicts, then push again
- If you accidentally edited someone else's requirement file, stop and coordinate before pushing
- If validation fails, fix the file before asking for review
- If you are unsure where a requirement belongs, ask the category owner first, then update dependencies once placement is settled
