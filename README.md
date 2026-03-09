# AI Datacenter Network Infrastructure Requirements

**Course:** SMU Network Engineering Special Topics — Spring 2026  
**Deliverable:** A vendor-neutral RFP requirements package for network infrastructure supporting 150,000+ NVIDIA GPUs

This repository is a collaborative authoring environment for 8 students producing a
single professional requirements package. One team focuses on inferencing, one team
focuses on distributed training, and both teams must write in one consistent voice.

## Teams

| Team | Focus | Students | Directory |
|------|-------|----------|-----------|
| Inferencing | Real-time AI inference serving network | 4 | `teams/inferencing/` |
| Training | Large-scale distributed LLM training network | 4 | `teams/training/` |

## Start Here

Read these in order the first time you open the repo:

1. [Student Onboarding Guide](guides/ONBOARDING.md)
2. [Contributing Guide](CONTRIBUTING.md)
3. [Git Quick-Start](guides/GIT-QUICKSTART.md)
4. [Python Environment Setup](guides/PYTHON-SETUP.md)
5. [Writing Style Guide](standards/writing-style-guide.md)
6. [Requirement Template](standards/requirement-template.md)
7. [LLM Workflow](guides/LLM-WORKFLOW.md)
8. [Category Assignments](guides/CATEGORY-ASSIGNMENTS.md)
9. [Cross-Team Coordination Guide](guides/CROSS-TEAM-COORDINATION.md)

## What “Done” Looks Like

The final package should read like one professionally authored RFP, not 8 separate
student submissions. A requirement is ready for check-in only when it:

- uses the template exactly
- uses RFC 2119 language correctly
- is vendor-neutral in the requirement statement
- includes measurable, testable criteria
- cites relevant standards or source material
- has been reviewed with the quality gate and validated with the script
- does not duplicate or contradict related requirements

## Daily Workflow

```bash
git pull
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
git add <file>
git commit -m "Add or update requirement"
git push
```

If you add `make`, the common shortcuts are:

```bash
make validate FILE=teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
make check
make build
make pdf
make progress
```

## Key Documents

| Goal | Read This |
|------|-----------|
| Understand the project | [guides/ONBOARDING.md](guides/ONBOARDING.md) |
| Follow the exact contribution workflow | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Learn the git commands you actually need | [guides/GIT-QUICKSTART.md](guides/GIT-QUICKSTART.md) |
| Set up Python for the scripts | [guides/PYTHON-SETUP.md](guides/PYTHON-SETUP.md) |
| Compile the LaTeX package to PDF | [guides/LATEX-PDF-SETUP.md](guides/LATEX-PDF-SETUP.md) |
| Keep your writing consistent | [standards/writing-style-guide.md](standards/writing-style-guide.md) |
| Copy the correct structure | [standards/requirement-template.md](standards/requirement-template.md) |
| Use LLMs safely and consistently | [guides/LLM-WORKFLOW.md](guides/LLM-WORKFLOW.md) |
| Review examples of strong and weak requirements | [guides/REQUIREMENT-EXAMPLES.md](guides/REQUIREMENT-EXAMPLES.md) |
| Understand shared-team handoffs | [guides/CROSS-TEAM-COORDINATION.md](guides/CROSS-TEAM-COORDINATION.md) |
| See the semester pacing model | [guides/PROJECT-ROADMAP.md](guides/PROJECT-ROADMAP.md) |
| Check common student questions | [guides/FAQ.md](guides/FAQ.md) |
| Understand the build and validation scripts | [scripts/README.md](scripts/README.md) |

## Repository Map

```text
requirements/
├── guides/                 Student workflow, collaboration, and project guidance
├── research/               Vendor blueprints and topic briefs
├── scripts/                Validation, build, and progress utilities
├── standards/              Templates, glossary, prompts, and quality gates
├── teams/                  Team directories and category-owned requirement folders
└── output/                 Generated artifacts (gitignored)
```

## Publishing Workflow

The final deliverable is a single consolidated RFP package assembled from hundreds
of individual requirement files across 20 categories and 2 teams. The scripts in
[`scripts/`](scripts/README.md) automate the pipeline from authoring through
validation to package generation:

```text
Author requirement  →  Validate file  →  Commit & push  →  Validate package  →  Build outputs
```

**Validate** a single requirement before committing:

```bash
python3 scripts/validate-requirement.py <file>
```

**Check** the full package for cross-file issues (duplicate IDs, dangling
dependencies, inconsistencies across teams):

```bash
python3 scripts/build-package.py --validate-only
```

**Build** the consolidated package into `output/`:

```bash
python3 scripts/build-package.py
```

This produces three artifacts:

| Output | Purpose |
|--------|---------|
| `requirements-package.md` | Readable Markdown package with table of contents |
| `requirements-package.tex` | LaTeX source — compile to PDF locally or via [Overleaf](https://www.overleaf.com) ([setup guide](guides/LATEX-PDF-SETUP.md)) |
| `requirements-index.json` | Machine-readable index of every requirement with metadata |

**Track progress** across all categories and teams:

```bash
python3 scripts/progress-dashboard.py
```

See [`scripts/README.md`](scripts/README.md) for full documentation on all
scripts, Makefile shortcuts, and the complete build pipeline.

## Research Use Policy

Use the material in `research/` to understand the technical landscape, not to copy
vendor language into requirements. Start with common patterns across vendors, then
translate those patterns into vendor-neutral, measurable requirements.
