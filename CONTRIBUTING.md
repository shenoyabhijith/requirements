# Contributing to the AI Datacenter Network Requirements Package

This is the **repeatable workflow** for normal work sessions.

If this is your first day in the repository, start with
[guides/ONBOARDING.md](./guides/ONBOARDING.md) first. After that, come back here
each time you create, edit, validate, commit, or push a requirement.

## Daily Workflow

1. `git pull`
2. Go to the correct team path and assigned category directory under [teams](./teams)

   - Use [teams/inferencing](./teams/inferencing) for inferencing work
   - Use [teams/training](./teams/training) for training work
3. Review nearby requirements so you do not duplicate existing work
4. If you are starting a new requirement, copy [standards/requirement-template.md](./standards/requirement-template.md) into a new unique file in that directory
5. Draft or revise one requirement per file
6. Validate the file:

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

7. Validate the package before push:

```bash
python3 scripts/build-package.py --validate-only
```

8. Stage only the files you intend to commit

```bash
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

9. Commit with a short descriptive message

```bash
git commit -m "Add training RDMA requirement"
```

10. `git push`

## Working Rules

- Everyone works directly on `main`
- Stay in your assigned category directories
- One requirement lives in one file
- Do not edit another student's requirement file without coordinating first
- Shared guidance documents may be edited by anyone, but pull first and keep commits small

## Before Every Commit

Confirm that:

- the template is fully filled in
- the REQ-ID, filename, team, and category all match
- the requirement statement is vendor-neutral
- the requirement statement uses `SHALL`, `SHOULD`, or `MAY` correctly
- the requirement includes measurable thresholds and units
- the compliance criteria are testable
- dependencies and references are populated or marked `None`
- placeholder text is gone
- the validator passes

## Common Commands

```bash
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
python3 scripts/build-package.py
make validate FILE=<file>
make check
make build
make progress
```

Use [scripts/README.md](./scripts/README.md) if you need the full command list.

## Using LLMs

- Give the model the template, category, team, and research context
- Do not accept invented vendor claims, measurements, or standards references
- Review and edit the output yourself
- Validate locally before commit

For the full AI-assisted workflow, use [guides/LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md).

## Claude Code Slash Commands

If you are using Claude Code, three slash commands automate the research-draft-validate
cycle. Run them from the repository root.

### `/research-category` — Find gaps and suggest requirements

```text
/research-category training 08-congestion-management
```

Reads the category README, existing requirements, related research topics, and the
style guide. Identifies topics not yet covered and suggests 3-5 new requirements with
REQ-IDs, titles, thresholds, and rationale sketches.

### `/write-requirement` — Draft and write a requirement file

```text
/write-requirement training 08-congestion-management REQ-TRN-CG-001 "ECN marking threshold configuration"
```

Reads all project context (template, style guide, glossary, category README, existing
requirements, research), checks for duplicate REQ-IDs, then drafts and writes a
complete requirement file following the template.

### `/validate-requirement` — Validate and fix a requirement

```text
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-001.md
```

Runs the validation script, performs a 12-point quality gate review (vendor neutrality,
RFC 2119 compliance, measurability, atomicity, and more), automatically fixes FAIL
items, and re-validates until the file passes.

### Typical Claude Code session

```text
/research-category training 08-congestion-management
# pick a suggestion from the list
/write-requirement training 08-congestion-management REQ-TRN-CG-001 "ECN marking threshold configuration"
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-001.md
# review, commit, push
```

## Coordinate Across Teams When

- topology assumptions change
- shared physical plant or optics are affected
- redundancy or failure-domain assumptions change
- external connectivity is involved
- acceptance testing methods need to align

Use [guides/CROSS-TEAM-COORDINATION.md](./guides/CROSS-TEAM-COORDINATION.md)
when a requirement touches both teams.

## If Something Goes Wrong

- If `git push` is rejected, run `git pull --rebase` and try again
- If you edited the wrong file or wrong team path, fix that before pushing
- If validation fails, fix the file before asking for review
- If you are unsure where a requirement belongs, ask before creating a new file
