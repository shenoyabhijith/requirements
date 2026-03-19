# Contributing to the AI Datacenter Network Requirements Package

This is the **repeatable workflow** for normal work sessions.

If this is your first day in the repository, start with
[guides/ONBOARDING.md](./guides/ONBOARDING.md) first. After that, come back here
each time you create, edit, validate, commit, or push a requirement.

## Before You Start

1. Open a terminal in the repository root.
2. Pull the latest changes:

```bash
git pull
```

3. Check [TOPICS.md](./TOPICS.md) to confirm which categories you own.
4. Go to your assigned category directory and review existing requirements so you
   do not duplicate work.

## Choose Your Workflow

This project supports two contribution paths. Pick the one that fits you.

### Path A: Claude Code (Recommended)

Claude Code automates the research-write-validate cycle. It reads all project
context (template, style guide, glossary, category README, research files)
automatically. For setup, see [guides/CLAUDE-CODE-SETUP.md](./guides/CLAUDE-CODE-SETUP.md).

**1. Research your category**

```text
/research-category training 08-congestion-management
```

This reads the category README, existing requirements, and research files, then
suggests 3-5 new requirements with REQ-IDs, thresholds, and rationale sketches.

**2. Write a requirement**

Pick a suggestion and run the command it provides (or write your own):

```text
/write-requirement training 08-congestion-management REQ-TRN-CG-003 "PFC watchdog timer threshold"
```

Claude Code drafts the requirement following the template, checks for duplicate
REQ-IDs, and writes the file directly.

**3. Validate**

```text
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-003.md
```

Runs the validation script and a 12-point quality gate review. Automatically fixes
FAIL items and re-validates.

**4. Commit and push**

```text
commit and push
```

Or do it yourself:

```bash
git add teams/training/08-congestion-management/REQ-TRN-CG-003.md
git commit -m "Add PFC watchdog timer requirement"
git push
```

**5. Repeat**

A single cycle takes roughly 5-10 minutes. In one session you can produce 3-6
validated requirements.

For the full Claude Code workflow, slash command reference, and examples, see
[guides/LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md).

---

### Path B: Manual (No LLM)

You can produce the same quality work without any AI tools. For the full manual
workflow, see
[guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md).

**1. Research your category**

Read these files:

- Your category README: `teams/<team>/<NN-category>/README.md`
- Linked research files under `research/topics/`
- Existing requirements in your category directory

**2. Copy the template**

```bash
cp standards/requirement-template.md \
   teams/training/08-congestion-management/REQ-TRN-CG-003.md
```

**3. Fill in the requirement**

Open the file in your editor (see
[guides/EDITING-FILES-ON-UBUNTU.md](./guides/EDITING-FILES-ON-UBUNTU.md)) and
replace every section with real content. Use
[standards/writing-style-guide.md](./standards/writing-style-guide.md) and
[standards/glossary.md](./standards/glossary.md) for terminology.

**4. Validate**

```bash
python3 scripts/validate-requirement.py teams/training/08-congestion-management/REQ-TRN-CG-003.md
python3 scripts/build-package.py --validate-only
```

Fix any FAIL or WARN items before committing.

**5. Commit and push**

```bash
git add teams/training/08-congestion-management/REQ-TRN-CG-003.md
git commit -m "Add PFC watchdog timer requirement"
git push
```

You can also upload files through the GitHub web interface instead of using Git.
See the [no-LLM guide](./guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md) for
instructions.

---

## Working Rules

- Everyone works directly on `main`
- Stay in your assigned category directories (see [TOPICS.md](./TOPICS.md))
- One requirement lives in one file
- Do not edit another student's requirement file without coordinating first
- Pull before you start, validate before you push

## Before Every Commit

Confirm that:

- [ ] The template is fully filled in — no placeholder text remains
- [ ] The REQ-ID, filename, team, and category all match
- [ ] The requirement statement uses exactly one SHALL, SHOULD, or MAY
- [ ] The requirement statement is vendor-neutral
- [ ] The requirement includes measurable thresholds with units
- [ ] The compliance criteria are testable
- [ ] Dependencies and references are populated or marked `None`
- [ ] The validation script passes

## Coordinate Across Teams When

- Topology assumptions change
- Shared physical plant or optics are affected
- Redundancy or failure-domain assumptions change
- External connectivity is involved
- Acceptance testing methods need to align

Use [guides/CROSS-TEAM-COORDINATION.md](./guides/CROSS-TEAM-COORDINATION.md)
when a requirement touches both teams.

## If Something Goes Wrong

- If `git push` is rejected, run `git pull --rebase` and try again
- If you edited the wrong file or wrong team path, fix that before pushing
- If validation fails, fix the file before committing
- If you are unsure where a requirement belongs, ask before creating a new file
