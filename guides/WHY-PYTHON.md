# Why Python?

You are not writing Python code in this course. However, the repository includes
Python scripts that automate validation, package building, and progress tracking.
You need a working Python environment so you can run these scripts before committing
and pushing your work.

For installation instructions, see [PYTHON-SETUP.md](./PYTHON-SETUP.md).

## What the Scripts Do

The repository has four Python scripts in the `scripts/` directory. All of them use
only the Python standard library — there are no extra packages to install.

### validate-requirement.py

Validates one or more requirement files against the project's quality gates. It
checks RFC 2119 compliance, vendor neutrality, metadata completeness, section
structure, and leftover placeholder text.

```bash
python3 scripts/validate-requirement.py <file> [<file> ...]
```

**When to run:** Before every commit. This is your primary pre-commit check.

**Example:**

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
```

Output will show PASS, WARN, or FAIL for each file.

---

### build-package.py

The main build tool. It scans all requirement files across both teams, validates
them, runs cross-reference checks (duplicate REQ-IDs, dangling dependencies), and
generates consolidated output artifacts: a Markdown package, a LaTeX source file
(with PDF compilation if LaTeX is installed), a JSON index, and a validation report.

```bash
# Validate only (no output files generated)
python3 scripts/build-package.py --validate-only

# Build the full package
python3 scripts/build-package.py

# Build for one team only
python3 scripts/build-package.py --team training

# Build a specific format
python3 scripts/build-package.py --format md
```

| Flag | Purpose |
|------|---------|
| `--validate-only` | Run validation and cross-checks without generating output files |
| `--team {inferencing\|training}` | Filter to one team (default: both) |
| `--format {md\|tex\|all}` | Output format (default: all) |

**When to run:**

- `--validate-only` before pushing, to catch cross-file issues like duplicate
  REQ-IDs or undefined dependencies
- Without flags when you want to generate the full RFP package in the `output/`
  directory

**Example:**

```bash
# Quick validation before pushing
python3 scripts/build-package.py --validate-only

# Full build
python3 scripts/build-package.py
```

---

### progress-dashboard.py

Displays an ASCII table showing requirement counts and status breakdown
(Draft / Review / Final) by team and category. Useful for tracking overall
progress and spotting underdeveloped categories.

```bash
python3 scripts/progress-dashboard.py
```

No arguments or flags. It scans all requirements and prints a summary.

**When to run:** Any time you want to check how many requirements exist across the
project, or to see which categories need more work.

---

### sync-category-guides.py

Regenerates all `README.md` files in the `teams/` category directories from the
canonical category definitions. This is a housekeeping tool — it overwrites the
category READMEs with the latest guidance.

```bash
python3 scripts/sync-category-guides.py
```

**When to run:** Rarely. The instructor runs this when updating category guidance.
Students should not need to run this script or edit the generated README files
directly.

## Summary

| Script | What It Does | Who Runs It | How Often |
|--------|-------------|-------------|-----------|
| `validate-requirement.py` | Validates individual requirement files | Every student | Before every commit |
| `build-package.py` | Validates the full package and generates output | Every student | Before pushing |
| `progress-dashboard.py` | Shows progress by team and category | Students and instructor | As needed |
| `sync-category-guides.py` | Regenerates category README files | Instructor only | When guidance changes |

## Common Workflow

A typical session looks like this:

```bash
# 1. Write or edit a requirement file

# 2. Validate the single file
python3 scripts/validate-requirement.py teams/training/01-network-topology/REQ-TRN-TOPO-001.md

# 3. Fix any FAIL or WARN issues

# 4. Validate the full package
python3 scripts/build-package.py --validate-only

# 5. If everything passes, commit and push
git add teams/training/01-network-topology/REQ-TRN-TOPO-001.md
git commit -m "Add pod scale-unit requirement for training"
git push
```
