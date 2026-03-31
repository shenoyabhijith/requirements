# AI Datacenter Network Infrastructure Requirements

**Course:** SMU Network Engineering Special Topics — Spring 2026
**Deliverable:** Vendor-neutral RFP requirements package for network infrastructure supporting 20,000 NVIDIA GPUs

Eight students collaboratively write one professional requirements package. Each
student owns the same set of categories across both the inferencing and training
teams. The final product is a single document that could be sent to network vendors
for competitive bids.

See the [example PDF](examples/requirements-package.pdf) to understand what we are
building.

## Quick Start

**New to the project?** Start here:

1. Watch the [Zoom overview video](guides/ONBOARDING.md#zoom-overview-video)
2. Read [ONBOARDING.md](guides/ONBOARDING.md) — one-time setup and orientation
3. Read [CONTRIBUTING.md](CONTRIBUTING.md) — the workflow you follow every session

**Already set up?** See [TLDR.md](TLDR.md) for the shortest possible reference.

## Your Workflow

### With Claude Code (Recommended)

```text
git pull
/research-category training 08-congestion-management
/write-requirement training 08-congestion-management REQ-TRN-CG-003 "PFC watchdog timer"
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-003.md
commit and push
```

### Without Claude Code

```bash
git pull
cp standards/requirement-template.md teams/training/08-congestion-management/REQ-TRN-CG-003.md
# edit the file
python3 scripts/validate-requirement.py teams/training/08-congestion-management/REQ-TRN-CG-003.md
python3 scripts/build-package.py --validate-only
git add teams/training/08-congestion-management/REQ-TRN-CG-003.md
git commit -m "Add PFC watchdog timer requirement"
git push
```

## Teams

| Team | Focus | Directory |
|------|-------|-----------|
| Inferencing | Real-time AI inference serving | [teams/inferencing](teams/inferencing) |
| Training | Large-scale distributed LLM training | [teams/training](teams/training) |

Both teams share the same 20 categories, template, style guide, and validation
tools. See [TOPICS.md](TOPICS.md) for student-to-category assignments.

## Repository Structure

```
requirements/
├── CONTRIBUTING.md        Day-to-day workflow
├── TOPICS.md              Student category assignments
├── TLDR.md                Shortest possible reference
├── guides/                Setup and workflow guides
├── standards/             Template, style guide, glossary
├── research/              Technical background and topic briefs
├── teams/
│   ├── inferencing/       Inferencing team requirements
│   └── training/          Training team requirements
├── scripts/               Validation, build, and progress tools
├── examples/              Example outputs including PDF
└── output/                Generated files (gitignored)
```

## Setup Guides

Follow these in order on your first day:

| Step | Guide |
|------|-------|
| 1 | [ONBOARDING.md](guides/ONBOARDING.md) — project overview and orientation |
| 2 | [GIT-QUICKSTART.md](guides/GIT-QUICKSTART.md) — Ubuntu/WSL Git and SSH key setup |
| 3 | [EDITING-FILES-ON-UBUNTU.md](guides/EDITING-FILES-ON-UBUNTU.md) — text editor setup |
| 4 | [PYTHON-SETUP.md](guides/PYTHON-SETUP.md) — Python 3.12 for validation scripts |
| 5 | [NODEJS-SETUP.md](guides/NODEJS-SETUP.md) — Node.js for Claude Code |
| 6 | [CLAUDE-CODE-SETUP.md](guides/CLAUDE-CODE-SETUP.md) — Anthropic account and CLI |

Don't want to use AI tools? See [WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md).

## Guides

| Guide | Purpose |
|-------|---------|
| [WHY-GIT.md](guides/WHY-GIT.md) | Why we use version control |
| [WHY-PYTHON.md](guides/WHY-PYTHON.md) | Why we need Python and what the scripts do |
| [WHY-CLAUDE-CODE.md](guides/WHY-CLAUDE-CODE.md) | How the slash commands and AI workflow work |
| [WHY-REQUIREMENTS-AS-SEPARATE-FILES.md](guides/WHY-REQUIREMENTS-AS-SEPARATE-FILES.md) | Why one file per requirement |
| [LLM-WORKFLOW.md](guides/LLM-WORKFLOW.md) | Full Claude Code and web LLM workflow |
| [REQUIREMENT-EXAMPLES.md](guides/REQUIREMENT-EXAMPLES.md) | Completed requirement examples |
| [LATEX-PDF-SETUP.md](guides/LATEX-PDF-SETUP.md) | Compiling the PDF locally |
| [FAQ.md](guides/FAQ.md) | Common student questions |

## Building the Package

```bash
# Validate only
python3 scripts/build-package.py --validate-only

# Build everything (Markdown, LaTeX, PDF, JSON index)
python3 scripts/build-package.py

# Check progress by team and category
python3 scripts/progress-dashboard.py
```

Output goes to `output/`. See the [example PDF](examples/requirements-package.pdf)
for what the assembled package looks like.
