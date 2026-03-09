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
4. [Writing Style Guide](standards/writing-style-guide.md)
5. [Requirement Template](standards/requirement-template.md)
6. [LLM Workflow](guides/LLM-WORKFLOW.md)
7. [Category Assignments](guides/CATEGORY-ASSIGNMENTS.md)
8. [Cross-Team Coordination Guide](guides/CROSS-TEAM-COORDINATION.md)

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
make progress
```

## Key Documents

| Goal | Read This |
|------|-----------|
| Understand the project | [guides/ONBOARDING.md](guides/ONBOARDING.md) |
| Follow the exact contribution workflow | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Learn the git commands you actually need | [guides/GIT-QUICKSTART.md](guides/GIT-QUICKSTART.md) |
| Keep your writing consistent | [standards/writing-style-guide.md](standards/writing-style-guide.md) |
| Copy the correct structure | [standards/requirement-template.md](standards/requirement-template.md) |
| Use LLMs safely and consistently | [guides/LLM-WORKFLOW.md](guides/LLM-WORKFLOW.md) |
| Review examples of strong and weak requirements | [guides/REQUIREMENT-EXAMPLES.md](guides/REQUIREMENT-EXAMPLES.md) |
| Understand shared-team handoffs | [guides/CROSS-TEAM-COORDINATION.md](guides/CROSS-TEAM-COORDINATION.md) |
| See the semester pacing model | [guides/PROJECT-ROADMAP.md](guides/PROJECT-ROADMAP.md) |
| Check common student questions | [guides/FAQ.md](guides/FAQ.md) |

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

## Common Commands

```bash
# Validate one file
python3 scripts/validate-requirement.py <file>

# Validate the whole package without building
python3 scripts/build-package.py --validate-only

# Build Markdown, LaTeX, and JSON outputs
python3 scripts/build-package.py

# Show completion status by team/category
python3 scripts/progress-dashboard.py
```

## Research Use Policy

Use the material in `research/` to understand the technical landscape, not to copy
vendor language into requirements. Start with common patterns across vendors, then
translate those patterns into vendor-neutral, measurable requirements.
