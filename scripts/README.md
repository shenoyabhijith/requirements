# Scripts

Automation tools for validating, building, and tracking the requirements package.
All scripts run from the repository root with Python 3.

## Quick Reference

| Command | What It Does |
|---------|-------------|
| `python3 scripts/validate-requirement.py <file>` | Validate one or more requirement files |
| `python3 scripts/build-package.py --validate-only` | Validate all requirements without building |
| `python3 scripts/build-package.py` | Build the full package (Markdown + LaTeX + JSON) |
| `python3 scripts/build-package.py --format md` | Build Markdown output only |
| `python3 scripts/build-package.py --format tex` | Build LaTeX output only |
| `python3 scripts/build-package.py --team training` | Build for one team only |
| `python3 scripts/progress-dashboard.py` | Show requirement count and status by team/category |
| `python3 scripts/sync-category-guides.py` | Regenerate all category README files |

Makefile shortcuts are also available (see below).

## Scripts

### validate-requirement.py

Validates one or more requirement files against the project quality gates.
Accepts both `.md` and `.json` formats.

**What it checks:**

- REQ-ID format and filename match
- All required template sections are present and non-empty
- RFC 2119 language in the requirement statement
- Vendor neutrality (flags vendor product names)
- Measurable thresholds with units
- Placeholder text removal
- Metadata completeness (author, team, date, status)
- Category domain and priority validity
- Compliance criteria structure (Full / Partial / Non-Compliance)

**Output:** PASS, WARN, or FAIL per file with specific error messages.

**When to run:** Before every commit. This is the main script students should
run before check-in.

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
```

### build-package.py

The main build script. Collects all requirement files from `teams/`, validates
them, and generates the consolidated RFP package.

**Build outputs** (written to `output/`):

| File | Format | Purpose |
|------|--------|---------|
| `requirements-package.md` | Markdown | Readable consolidated package with table of contents |
| `requirements-package.tex` | LaTeX | Print-ready document (compile with `pdflatex`) |
| `requirements-index.json` | JSON | Machine-readable index of all requirements |
| `validation-report.md` | Markdown | Full validation results for all files |

**Build pipeline:**

1. Scans `teams/` for all `REQ-*.md` and `REQ-*.json` files
2. Validates each file (same checks as `validate-requirement.py`)
3. Runs cross-reference checks (duplicate REQ-IDs, dangling dependencies)
4. Generates `validation-report.md`
5. If not `--validate-only`: generates the package outputs

**Options:**

- `--validate-only` — run validation and cross-checks, skip package generation
- `--team {inferencing,training}` — filter to one team
- `--format {md,tex,all}` — choose output format (default: all)

```bash
# Validate everything
python3 scripts/build-package.py --validate-only

# Build the full package
python3 scripts/build-package.py

# Build only the training team's Markdown output
python3 scripts/build-package.py --team training --format md
```

### progress-dashboard.py

Displays a progress summary showing requirement counts and status breakdown
(Draft / Review / Final) by team and category. Useful for tracking coverage
and identifying underdeveloped categories.

```bash
python3 scripts/progress-dashboard.py
```

### sync-category-guides.py

Regenerates all category `README.md` files under `teams/` from the canonical
guidance definitions in the script. Run this when category guidance, topics,
or related-category mappings are updated.

**Warning:** This overwrites existing category READMEs. Any manual edits to
those files (such as the "Relevant Research" sections) will be lost unless the
script is updated to preserve them.

```bash
python3 scripts/sync-category-guides.py
```

## Makefile Shortcuts

The repository includes a `Makefile` for convenience:

```bash
make validate FILE=teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
make check        # validate-only across all requirements
make build        # full package build
make build-md     # Markdown output only
make build-tex    # LaTeX output only
make pdf          # build .tex and compile to PDF
make progress     # show progress dashboard
make category-guides  # regenerate category READMEs
make clean        # delete output/ directory
```

## Publishing Workflow

The build pipeline produces the deliverable package from individual requirement
files. Here is the end-to-end flow from authoring to final output:

```text
Author requirement
       ↓
validate-requirement.py <file>     ← fix errors before committing
       ↓
git add / git commit / git push    ← small, frequent commits to main
       ↓
build-package.py --validate-only   ← catch cross-file issues (duplicates, dangling deps)
       ↓
build-package.py                   ← generate consolidated package in output/
       ↓
Review output/ artifacts           ← inspect Markdown, LaTeX, and JSON outputs
       ↓
Compile LaTeX (if needed)          ← pdflatex output/requirements-package.tex
```

### What Goes Into the Package

The build script automatically collects every `REQ-*.md` and `REQ-*.json` file
under `teams/`. Files are organized by team and category in the output. Only
files that follow the naming convention `REQ-{INF|TRN}-{CAT}-{NNN}` are
included.

### What Does NOT Go Into the Package

- Category `README.md` files (guidance only, not requirements)
- Research material (`research/`)
- Standards and templates (`standards/`)
- Guides (`guides/`)
- Scripts and automation (`scripts/`)

### Compiling the PDF

The build script generates LaTeX source but does not compile it to PDF. To
produce the final PDF, run `pdflatex` after building:

```bash
python3 scripts/build-package.py
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

Run `pdflatex` twice so the table of contents and page references are correct.

If `make pdf` or `pdflatex` fails on Ubuntu with `pdflatex: not found`, install:

```bash
sudo apt update
sudo apt install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended
```

If you do not have LaTeX installed locally, paste the `.tex` content into
[Overleaf](https://www.overleaf.com) to compile and download the PDF in your
browser. See [guides/LATEX-PDF-SETUP.md](../guides/LATEX-PDF-SETUP.md) for full
installation instructions on all platforms.

### Output Directory

The `output/` directory is gitignored. Each student builds locally to verify
their work. The final package is built for submission at the end of the
semester.
