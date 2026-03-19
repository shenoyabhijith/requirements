# Why Requirements as Separate Files?

Every requirement in this project lives in its own Markdown file. This is a
deliberate design choice, not a limitation. Keeping requirements in individual files
solves four problems at once: merge conflicts, AI context focus, script-based
validation, and package generation.

## Problem 1: Git Merge Conflicts

Eight students are pushing to `main` simultaneously. If all requirements lived in
a single document, every commit would touch the same file, and Git would produce
merge conflicts constantly. Students would spend more time resolving conflicts than
writing requirements.

With one file per requirement:

- Two students can work on different requirements in the same category at the same
  time without conflicting
- Commits are small and specific — one file added or changed per commit
- `git pull` almost never produces a conflict because students own different files
- The Git history clearly shows who wrote or changed each requirement

This is the same reason large software projects keep one class or module per file
rather than putting everything in a single source file.

## Problem 2: Focused AI Context

Claude Code (and any LLM) works best when it has focused, relevant context rather
than an entire document dumped into the conversation.

With one file per requirement:

- The `/write-requirement` skill reads only the files that matter: the template,
  style guide, glossary, category README, existing requirements in that category,
  and linked research. It does not need to parse a 200-page master document.
- The `/validate-requirement` skill checks one requirement at a time against the
  quality gate, producing clear PASS/WARN/FAIL results for that specific file.
- The `/research-category` skill reads existing requirements to identify gaps. With
  separate files, it can list exactly which topics are covered and which are missing.
- When you ask Claude Code to review or edit a requirement, it reads just that file
  and its dependencies — not hundreds of unrelated requirements.

A single monolithic document would either exceed the AI context window or force the
model to work with a truncated, incomplete view of the project.

## Problem 3: Automated Validation and Progress Tracking

The repository includes Python scripts that depend on the one-file-per-requirement
structure:

**validate-requirement.py** validates a single file by checking:

- Template section structure
- RFC 2119 keyword usage
- Vendor neutrality
- Metadata consistency (REQ-ID matches filename, team, and category)
- Placeholder text removal

This works because each file is self-contained. The script can give a clear
PASS or FAIL for one requirement without parsing a larger document.

**build-package.py** scans the `teams/` directory tree to:

- Find all requirement files by glob pattern (`REQ-*.md`)
- Detect duplicate REQ-IDs across the entire project
- Find dangling dependency references (a requirement references a REQ-ID that
  does not exist)
- Generate a validation report with per-file results

This cross-referencing is straightforward because each file has a predictable
name, location, and internal structure.

**progress-dashboard.py** counts requirements by team, category, and status
(Draft / Review / Final) by scanning the directory tree. The file count per
directory directly shows how much work each category has.

None of these scripts would work as simply or reliably with a monolithic document.

## Problem 4: Package Generation

The final deliverable is a professional PDF document assembled from all individual
requirement files. The `build-package.py` script:

1. Collects all `REQ-*.md` files across both teams
2. Sorts them by category and REQ-ID
3. Assembles them into a single Markdown document with a table of contents
4. Generates LaTeX source and compiles it to PDF
5. Produces a JSON index for machine-readable access

Individual files make this assembly predictable:

- Each file follows the same template, so the assembler knows exactly where to find
  the title, statement, rationale, and parameters
- Categories are determined by directory path, so the table of contents builds itself
- The sort order is determined by REQ-ID, so requirements appear in a logical
  sequence without manual reordering

The result is a package that reads like a single authored document, even though 8
students wrote it across 40 directories.

## The File Naming Convention

Each file follows the pattern:

```text
teams/<team>/<NN-category>/REQ-{INF|TRN}-{CAT}-{NNN}.md
```

This encodes four pieces of information in the path and filename:

| Component | What It Tells You |
|-----------|------------------|
| `teams/training/` or `teams/inferencing/` | Which team owns it |
| `08-congestion-management/` | Which category it belongs to |
| `REQ-TRN-CG-` | Team prefix and category code |
| `001` | Sequence number within the category |

This means you can determine the team, category, and identity of any requirement
just by looking at its filename — no need to open the file.

## Summary

| Concern | Single Document | Separate Files |
|---------|----------------|----------------|
| Merge conflicts | Constant — every commit touches the same file | Rare — students work on different files |
| AI context | Entire document must be loaded | Only relevant files are read |
| Validation | Must parse sections out of a large document | Each file is self-contained and testable |
| Progress tracking | Requires parsing internal structure | File count per directory |
| Package generation | Already assembled, hard to reorder or filter | Assembled automatically in sorted order |
| Git history | Every change is in the same file | Clear per-requirement history |
