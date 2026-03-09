# Examples

This directory contains example generated outputs copied from `output/`.

These files show what the repository automation can produce after requirements are
validated and assembled into a consolidated package.

## Included Example Files

- [requirements-package.md](./requirements-package.md) — consolidated Markdown version of the requirements package
- [requirements-package.pdf](./requirements-package.pdf) — compiled PDF version of the package
- [requirements-index.json](./requirements-index.json) — machine-readable index of requirement IDs, categories, priorities, and file paths
- [validation-report.md](./validation-report.md) — validation summary showing whether requirements passed or failed repository checks

## How These Files Are Created

### 1. Validate and build the package

Run:

```bash
python3 scripts/build-package.py
```

This generates the main build artifacts in `output/`, including:

- `requirements-package.md`
- `requirements-package.tex`
- `requirements-index.json`
- `validation-report.md`

### 2. Compile the PDF

The build script generates LaTeX source, not the PDF itself. To produce the PDF,
run:

```bash
make pdf
```

or:

```bash
python3 scripts/build-package.py --format tex
cd output
pdflatex requirements-package.tex
pdflatex requirements-package.tex
```

Run `pdflatex` twice so the table of contents and references are correct.

If `pdflatex` is missing on Ubuntu / WSL, see
[guides/LATEX-PDF-SETUP.md](../guides/LATEX-PDF-SETUP.md).

## How These Example Files Help Students

- `requirements-package.md` shows what the final assembled document looks like
- `requirements-package.pdf` shows the print-ready deliverable
- `validation-report.md` shows how the repository reports package health
- `requirements-index.json` shows how requirement metadata can be tracked programmatically

## Related Commands

```bash
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
python3 scripts/build-package.py
python3 scripts/progress-dashboard.py
make pdf
```

Use `progress-dashboard.py` to track category/status coverage during authoring, and
use `validation-report.md` to verify whether the package is in a healthy state before
submission.
