# AI Datacenter Network Infrastructure Requirements

**Course:** SMU Network Engineering Special Topics — Spring 2026  
**Deliverable:** A vendor-neutral RFP requirements package for network infrastructure supporting 150,000+ NVIDIA GPUs

This repository is where 8 students collaboratively build one professional requirements
package. One team focuses on inferencing, one team focuses on distributed training,
and both teams must produce work that reads like one document.

## If You Only Read One File

Start with [TLDR.md](TLDR.md).

## Teams

Choose the team path that matches your assignment. Both teams use the same 20
category folders, but the requirements you write must stay in the correct team path.

| Team | Focus | Start Here |
|------|-------|------------|
| Inferencing | Real-time AI inference serving network | [teams/inferencing/README.md](teams/inferencing/README.md) |
| Training | Large-scale distributed LLM training network | [teams/training/README.md](teams/training/README.md) |

See [teams/README.md](teams/README.md) for the shared category map across both teams.

## First Time Here

Read these in order:

1. [guides/ONBOARDING.md](guides/ONBOARDING.md)  
   One-time orientation: what the project is, how the repo works, and what to do first.
2. [CONTRIBUTING.md](CONTRIBUTING.md)  
   The repeatable workflow for every normal work session.
3. [guides/GIT-QUICKSTART.md](guides/GIT-QUICKSTART.md)  
   The git commands students actually need.
4. [guides/PYTHON-SETUP.md](guides/PYTHON-SETUP.md)  
   Required so the validation and build scripts work on your machine.
5. [standards/writing-style-guide.md](standards/writing-style-guide.md) and [standards/requirement-template.md](standards/requirement-template.md)  
   The writing rules and the required file structure.
6. [teams/README.md](teams/README.md), then your team README  
   Use this to find the correct inferencing or training path and the category list you will work in.

## Every Time You Work

1. `git pull`
2. Go to the correct team path and category directory
   Use `teams/inferencing/...` for inferencing work or `teams/training/...` for training work.
3. If you are starting a new requirement, copy the template into that directory
4. Edit the requirement
5. Validate the file
6. Validate the full package before pushing
7. Commit and push

Example:

```bash
git pull
cp standards/requirement-template.md teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md

# make sure this path matches your team and category
# use one unique file for each requirement
# edit the file

python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
python3 scripts/build-package.py --validate-only

git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Add training RDMA requirement"
git push
```

## Key Working Rules

- Work directly on `main`
- Pull before you start
- Stay in your assigned category directories
- Use one requirement per file
- Copy the template before starting a new requirement
- Do not use vendor product names in the requirement statement
- Do not commit without validation

## Where To Work

- `teams/inferencing/`  
  Inferencing team requirements. Start with [teams/inferencing/README.md](teams/inferencing/README.md).
- `teams/training/`  
  Training team requirements. Start with [teams/training/README.md](teams/training/README.md).
- `standards/`  
  Template, glossary, prompts, and writing rules
- `guides/`  
  Student workflow and setup guides
- `research/`  
  Technical background and topic briefs
- `scripts/`  
  Validation, build, and tracking tools
- `examples/`  
  Example generated outputs
- `output/`  
  Local generated files only; this directory is gitignored

## Most Useful Links

- [guides/LLM-WORKFLOW.md](guides/LLM-WORKFLOW.md)
- [guides/REQUIREMENT-EXAMPLES.md](guides/REQUIREMENT-EXAMPLES.md)
- [teams/README.md](teams/README.md)
- [guides/CATEGORY-ASSIGNMENTS.md](guides/CATEGORY-ASSIGNMENTS.md)
- [guides/CROSS-TEAM-COORDINATION.md](guides/CROSS-TEAM-COORDINATION.md)
- [guides/FAQ.md](guides/FAQ.md)
- [guides/LATEX-PDF-SETUP.md](guides/LATEX-PDF-SETUP.md)
- [scripts/README.md](scripts/README.md)
- [examples/README.md](examples/README.md)  
  See the example assembled package and PDF so you can understand how individual requirement files become one submission document.

## Build Outputs

Build the package with:

```bash
python3 scripts/build-package.py
```

That generates:

- `output/requirements-package.md`
- `output/requirements-package.tex`
- `output/requirements-index.json`
- `output/validation-report.md`

To compile the PDF locally, see [guides/LATEX-PDF-SETUP.md](guides/LATEX-PDF-SETUP.md).
To see a finished example package, including the example PDF, see
[examples/README.md](examples/README.md).

## Research Rule

Use the material in `research/` to understand the technical landscape. Do not copy
vendor language into requirement statements.
