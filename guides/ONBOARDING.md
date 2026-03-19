# Student Onboarding Guide

Welcome to the SMU Network Engineering Special Topics project. In this course, you
and your classmates will work together as a single engineering team to produce a
vendor-neutral RFP requirements package for an AI datacenter network. This
repository is the shared workspace where all of that work happens — every
requirement you write, every validation you run, and every review you perform takes
place here. The goal is a professional deliverable that reads like it was written by
one team, not eight individual students.

## How To Use This Guide

This is the **one-time orientation guide** for the project.

After you finish the initial setup and understand the project structure, switch to
[CONTRIBUTING.md](../CONTRIBUTING.md) for the **repeatable workflow** you should
follow every time you create, edit, validate, commit, or push requirements.

## What You Are Producing

Your class is acting as a network engineering consulting team defining requirements
for an AI datacenter network that supports 20,000 NVIDIA GPUs.

The final deliverable is a professional requirements package that:

- could be sent to multiple vendors for competitive bids
- contains roughly 120-200 atomic requirements
- covers both inferencing and distributed training needs
- reads like one document, not 8 independent student submissions

See the [example PDF](../examples/requirements-package.pdf) for what the assembled
package looks like today. This is generated automatically from the individual
requirement files by `python3 scripts/build-package.py`.

## Two Teams, One Package

| Team | Focus | Directory |
|------|-------|-----------|
| Inferencing | Real-time AI inference serving | `teams/inferencing/` |
| Training | Large-scale distributed LLM training | `teams/training/` |

Both teams use the same template, style guide, glossary, and validation tools. The
teams are separate for authorship, but the final RFP is shared.

## Zoom Overview Video

Watch this recorded walkthrough before starting the setup steps below. It covers
the project structure, toolchain, and workflow end-to-end.

- **Link:** [Project Overview Recording](https://smu.zoom.us/rec/share/YwMoS0E23qvqgcn3HfxT8RO0duBWZOSDlgMIdbshSSQ7yiQSRFWlO9eT_iEmEc3S.euwLFzdOM8eszpNn?startTime=1773877888000)
- **Passcode:** `xyT1k+P6`

## First-Day Path

Do these in order the first time you work in this repository:

### 1. Understand the project

Read:

- [README.md](../README.md)
- the rest of this guide

Goal:

- understand what the class is producing
- understand the difference between the inferencing and training teams
- understand how the repository is organized

### 2. Get your tools working

Read and follow these setup guides in order:

- [guides/WHY-GIT.md](./WHY-GIT.md) — why we use Git and what the key concepts mean
- [guides/GIT-QUICKSTART.md](./GIT-QUICKSTART.md) — clone the repo and configure Git
- [guides/EDITING-FILES-ON-UBUNTU.md](./EDITING-FILES-ON-UBUNTU.md) — set up a text editor (VS Code, nano, or vim)
- [guides/WHY-PYTHON.md](./WHY-PYTHON.md) — why we need Python and what the scripts do
- [guides/PYTHON-SETUP.md](./PYTHON-SETUP.md) — install Python 3.12 for validation scripts
- [guides/NODEJS-SETUP.md](./NODEJS-SETUP.md) — install Node.js 22 (required for Claude Code)
- [guides/CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md) — set up an Anthropic account and install Claude Code
- [guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md) — alternative workflow if you prefer not to use AI tools

Goal:

- clone the repository
- configure Git
- make sure Python and the validation scripts run on your machine
- install Node.js and Claude Code
- authenticate Claude Code with your Anthropic Pro account

### 3. Learn the writing rules

Read:

- [standards/writing-style-guide.md](../standards/writing-style-guide.md)
- [standards/requirement-template.md](../standards/requirement-template.md)
- [guides/REQUIREMENT-EXAMPLES.md](./REQUIREMENT-EXAMPLES.md)

Goal:

- see what a requirement file looks like
- understand the quality bar before you start writing

### 4. Learn the team workflow

Read:

- [CONTRIBUTING.md](../CONTRIBUTING.md)
- [guides/CATEGORY-ASSIGNMENTS.md](./CATEGORY-ASSIGNMENTS.md)
- [guides/CROSS-TEAM-COORDINATION.md](./CROSS-TEAM-COORDINATION.md)

Goal:

- understand the day-to-day workflow
- know which categories you own
- avoid conflicts with teammates

### 5. Understand the project design

Read:

- [guides/WHY-REQUIREMENTS-AS-SEPARATE-FILES.md](./WHY-REQUIREMENTS-AS-SEPARATE-FILES.md)
- [guides/WHY-CLAUDE-CODE.md](./WHY-CLAUDE-CODE.md)

Goal:

- understand why each requirement is its own file (merge conflicts, AI context, validation, PDF generation)
- understand the research-write-validate cycle and the three slash commands

### 6. Learn the full LLM workflow (or the manual alternative)

Read one of:

- [guides/LLM-WORKFLOW.md](./LLM-WORKFLOW.md) — if you plan to use Claude Code or a web-based LLM
- [guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md) — if you prefer to work without AI tools

Goal:

- understand how to draft, review, and submit requirements using your preferred workflow

## First-Day Checklist

- Read the **First-Day Path** above
- Clone the repository
- Configure your git name and email
- Set up Python and verify the scripts work — see [Python Setup](./PYTHON-SETUP.md)
- Set up Node.js — see [Node.js Setup](./NODEJS-SETUP.md)
- Set up Claude Code and log in — see [Claude Code Setup](./CLAUDE-CODE-SETUP.md)
- Run `python3 scripts/build-package.py --validate-only`
- Confirm your team and category ownership
- Read the research material relevant to your first category
- Create one requirement from the template
- Validate it before commit
- After this initial setup, use [CONTRIBUTING.md](../CONTRIBUTING.md) as your day-to-day workflow guide

## Repository Layout

```text
requirements/
├── README.md
├── CONTRIBUTING.md
├── guides/
├── research/
├── scripts/
├── standards/
├── teams/
└── output/
```

What each area is for:

- `guides/` -> student workflow, project management, and collaboration guidance
- `standards/` -> templates, glossary, prompts, and quality gates
- `research/` -> technical background and topic briefs
- `teams/` -> your actual requirement files and category guidance
- `scripts/` -> validation, package build, and progress reporting
- `output/` -> generated artifacts only

## Requirement Categories

Each team has the same 20 category directories:

| # | Directory | Code | Main Focus |
|---|-----------|------|------------|
| 01 | network-topology | TOPO | overall architecture, pods, rails, scale units |
| 02 | gpu-interconnect | GPU | backend GPU-to-GPU communication network |
| 03 | spine-leaf-architecture | SL | tiering, fan-out, super-spine decisions |
| 04 | switching-fabric | SF | forwarding, latency, port density, bandwidth |
| 05 | routing-protocols | RT | underlay and overlay control plane |
| 06 | load-balancing | LB | ECMP, adaptive routing, flow distribution |
| 07 | quality-of-service | QOS | traffic classes, prioritization, scheduling |
| 08 | congestion-management | CG | ECN, PFC, buffer management |
| 09 | rdma-transport | RDMA | RDMA transport behavior and guarantees |
| 10 | network-security | SEC | segmentation, access control, encryption |
| 11 | out-of-band-management | OOB | dedicated management access |
| 12 | monitoring-telemetry | MON | observability, alerting, telemetry export |
| 13 | cabling-optics | CAB | optics, media, labeling, reach |
| 14 | power-cooling | PWR | network equipment power and thermal constraints |
| 15 | high-availability | HA | resilience, redundancy, maintenance behavior |
| 16 | network-automation | AUTO | provisioning, intent validation, IaC |
| 17 | ip-addressing | IP | addressing, subnetting, IPAM |
| 18 | storage-networking | STOR | checkpoint, model, and storage traffic |
| 19 | external-connectivity | EXT | WAN, DCI, internet, north-south connectivity |
| 20 | performance-testing | PERF | acceptance testing and benchmarks |

Each category directory includes a local `README.md` describing what belongs there and
which topics students should cover.

## Git Workflow

This repository intentionally uses a simple workflow:

- everyone works on `main`
- everyone pulls before starting work
- students avoid conflicts by owning category directories
- commits should be small and specific

Use [guides/GIT-QUICKSTART.md](./GIT-QUICKSTART.md) for the exact commands. If you
remember only one rule, remember this one: `git pull` before you do anything else.

This section is only the high-level model. For the recurring contribution steps you
should follow during normal work, use [CONTRIBUTING.md](../CONTRIBUTING.md).

## Writing Your First Requirement

This section is here so you can get through your **first** contribution. After that,
use [CONTRIBUTING.md](../CONTRIBUTING.md) as the repeatable checklist for ongoing work.

### Step 1: Pick the Correct Directory

Work inside:

```text
teams/<inferencing|training>/<category>/
```

### Step 2: Copy the Template

```bash
cp standards/requirement-template.md \
   teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

### Step 3: Fill It In Completely

The most common early mistakes are:

- leaving placeholder text in the file
- writing more than one requirement in the statement
- using vendor names in the requirement statement
- forgetting quantitative thresholds or units
- forgetting dependencies and references

### Step 4: Validate

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

### Step 5: Commit and Push

```bash
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Add RDMA latency requirement for training fabric"
git push
```

## How LLMs Fit In

LLMs are optional, but strongly useful for drafting, reviewing, and normalizing
requirements when used carefully.

Use them to:

- draft from the template
- review against the quality gate
- tighten language and thresholds
- compare related requirements for gaps or contradictions

Do not use them to:

- invent standards references
- invent vendor claims
- skip your own review
- replace validation or peer review

The full process is documented in `guides/LLM-WORKFLOW.md`.

## Cross-Team Coordination

Some assumptions must line up across both teams, especially:

- topology and scale-unit design
- shared cabling and optics
- resilience model
- external connectivity
- performance testing methods

Use `guides/CROSS-TEAM-COORDINATION.md` when your category touches shared
infrastructure or shared evaluation criteria.

## Definition of Done

A requirement is ready for final review when:

- the file passes `validate-requirement.py`
- the statement is atomic, measurable, and vendor-neutral
- the rationale ties back to inferencing or training outcomes
- dependencies and references are explicit
- the requirement does not contradict related work
- the author could defend the thresholds in a vendor Q&A

The package is ready for submission when:

- the full repository passes `python3 scripts/build-package.py --validate-only`
- category coverage is balanced across teams
- shared assumptions are aligned
- the built package reads consistently across authors

## Common Commands

```bash
# Validate one file
python3 scripts/validate-requirement.py <file>

# Validate the full package
python3 scripts/build-package.py --validate-only

# Build output artifacts
python3 scripts/build-package.py

# Show progress by team/category
python3 scripts/progress-dashboard.py
```

## Where to Get Help

- Day-to-day contribution workflow -> [CONTRIBUTING.md](../CONTRIBUTING.md)
- Why Git -> [guides/WHY-GIT.md](./WHY-GIT.md)
- Git commands -> [guides/GIT-QUICKSTART.md](./GIT-QUICKSTART.md)
- Text editors on Ubuntu -> [guides/EDITING-FILES-ON-UBUNTU.md](./EDITING-FILES-ON-UBUNTU.md)
- Why Python and script overview -> [guides/WHY-PYTHON.md](./WHY-PYTHON.md)
- Python installation -> [guides/PYTHON-SETUP.md](./PYTHON-SETUP.md)
- Node.js installation -> [guides/NODEJS-SETUP.md](./NODEJS-SETUP.md)
- Claude Code setup -> [guides/CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md)
- Why Claude Code and slash commands -> [guides/WHY-CLAUDE-CODE.md](./WHY-CLAUDE-CODE.md)
- Why separate files -> [guides/WHY-REQUIREMENTS-AS-SEPARATE-FILES.md](./WHY-REQUIREMENTS-AS-SEPARATE-FILES.md)
- Compiling the PDF -> [guides/LATEX-PDF-SETUP.md](./LATEX-PDF-SETUP.md)
- Script documentation -> [scripts/README.md](../scripts/README.md)
- Style or terminology questions -> [standards/writing-style-guide.md](../standards/writing-style-guide.md)
- Template questions -> [standards/requirement-template.md](../standards/requirement-template.md)
- LLM usage -> [guides/LLM-WORKFLOW.md](./LLM-WORKFLOW.md)
- Working without an LLM -> [guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md)
- Category ownership -> [guides/CATEGORY-ASSIGNMENTS.md](./CATEGORY-ASSIGNMENTS.md)
- Cross-team overlap -> `guides/CROSS-TEAM-COORDINATION.md`
- Common student questions -> `guides/FAQ.md`
