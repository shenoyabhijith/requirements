# Suggested Project Roadmap

This roadmap gives the class a shared cadence without forcing a rigid calendar.
Treat each checkpoint as a quality gate before moving to the next one.

## Checkpoint 1: Orientation and Ownership

- Read the onboarding, git, template, style, and LLM workflow guides
- Confirm team/category ownership
- Build the package once locally
- Create your first requirement from the template

Exit criteria:
- Every student can clone, pull, validate, commit, and push
- Every category has an owner

## Checkpoint 2: Category Research Packets

- Read the relevant vendor blueprint summaries
- Read any topic briefs tied to your category
- Write down the 3-5 requirement topics your category must cover
- Identify likely dependencies on other categories

Exit criteria:
- Every category has a clear scope
- Overlaps and gaps are visible before drafting starts

## Checkpoint 3: First Draft Wave

- Draft the first 1-2 requirements in each owned category
- Run LLM review plus script validation on each draft
- Use the examples guide to normalize style and structure

Exit criteria:
- Every category has at least one validated requirement
- No placeholder text remains in committed files

## Checkpoint 4: Cross-Category Alignment

- Compare related categories within each team
- Resolve duplicate topics and contradictory thresholds
- Cross-check shared infrastructure categories across teams

Exit criteria:
- Dependencies are explicit
- Shared assumptions are aligned

## Checkpoint 5: Coverage Expansion

- Grow each category toward the 3-5 requirement target
- Add missing operational, resilience, and validation requirements
- Track progress by category and status

Exit criteria:
- The package is on a path toward 120-200 total requirements
- No category is clearly underdeveloped

## Checkpoint 6: Peer Review and Normalization

- Peer review another student's category using `standards/quality-gate-prompt.md`
- Normalize terminology, units, and tone
- Tighten rationale and compliance criteria

Exit criteria:
- Most requirements are in `Review` or `Final`
- The package reads consistently across authors

## Checkpoint 7: Final Assembly and Package Build

This is the publishing step that produces the deliverable RFP package.

1. Pull the latest changes and confirm all work is committed:

```bash
git pull
git status
```

2. Run full package validation to catch cross-file issues:

```bash
python3 scripts/build-package.py --validate-only
```

3. Fix all FAIL items and review all WARN items in `output/validation-report.md`

4. Build the final package:

```bash
python3 scripts/build-package.py
```

5. Compile the PDF from the LaTeX output:

```bash
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

   Or paste the `.tex` content into [Overleaf](https://www.overleaf.com) if you
   don't have LaTeX installed locally (see [LATEX-PDF-SETUP.md](./LATEX-PDF-SETUP.md)).

6. Inspect the generated outputs in `output/`:
   - `requirements-package.md` — read through for flow and consistency
   - `requirements-package.pdf` — review the print-ready PDF
   - `requirements-index.json` — verify requirement count and metadata
   - `validation-report.md` — confirm zero failures

7. Check the progress dashboard for coverage gaps:

```bash
python3 scripts/progress-dashboard.py
```

8. Confirm the final package has no obvious gaps across the 20 categories

Exit criteria:
- Final package builds cleanly with zero validation failures
- All requirements are in `Review` or `Final` status
- The package reads consistently across all authors and categories
- Team and instructor review can focus on substance, not format

## Recommended Working Rhythm

- Weekly: each student adds or refines at least 1-2 requirements
- Bi-weekly: each team does an internal consistency review
- At major checkpoints: the two teams compare shared infrastructure assumptions
