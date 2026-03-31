# Student Onboarding Guide

Welcome to the SMU Network Engineering Special Topics project. In this course, you
and your classmates will work together as a single engineering team to produce a
vendor-neutral RFP requirements package for an AI datacenter network supporting
20,000 NVIDIA GPUs. This repository is the shared workspace where all of that work
happens. The goal is a professional deliverable that reads like it was written by
one team, not eight individual students.

See the [example PDF](../examples/requirements-package.pdf) for what the assembled
package looks like. After onboarding, use [CONTRIBUTING.md](../CONTRIBUTING.md) as
your day-to-day workflow guide.

## Zoom Overview Video

Watch this recorded walkthrough before starting the setup steps below.

- **Link:** [Project Overview Recording](https://smu.zoom.us/rec/share/YwMoS0E23qvqgcn3HfxT8RO0duBWZOSDlgMIdbshSSQ7yiQSRFWlO9eT_iEmEc3S.euwLFzdOM8eszpNn?startTime=1773877888000)
- **Passcode:** `xyT1k+P6`

## Two Teams, One Package

| Team | Focus | Directory |
|------|-------|-----------|
| Inferencing | Real-time AI inference serving | `teams/inferencing/` |
| Training | Large-scale distributed LLM training | `teams/training/` |

Each student owns the same set of categories across both teams. See
[TOPICS.md](../TOPICS.md) for your category assignments.

## Step 1: Set Up Your Environment

You will work in Ubuntu 24.04 (via WSL or VMware). Follow these guides in order:

| Guide | What You Will Do |
|-------|-----------------|
| [WHY-GIT.md](./WHY-GIT.md) | Understand why we use version control |
| [GIT-QUICKSTART.md](./GIT-QUICKSTART.md) | Install Git, set up SSH keys, clone the repo, configure your identity |
| [EDITING-FILES-ON-UBUNTU.md](./EDITING-FILES-ON-UBUNTU.md) | Set up VS Code, nano, or another text editor |
| [PYTHON-SETUP.md](./PYTHON-SETUP.md) | Install Python 3.12 for the validation scripts |
| [NODEJS-SETUP.md](./NODEJS-SETUP.md) | Install Node.js 22+ (required for Claude Code) |
| [CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md) | Create an Anthropic Pro account and install Claude Code |

If you prefer not to use AI tools, see
[WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md)
for an alternative workflow using the GitHub web interface.

After setup, verify everything works:

```bash
git pull
python3 scripts/build-package.py --validate-only
claude --version
```

## Step 2: Learn the Writing Rules

Every requirement must follow the same template, style, and quality bar.

| Read This | Why |
|-----------|-----|
| [writing-style-guide.md](../standards/writing-style-guide.md) | RFC 2119 keywords, vendor neutrality, measurable thresholds |
| [requirement-template.md](../standards/requirement-template.md) | The exact structure every requirement file must follow |
| [glossary.md](../standards/glossary.md) | Preferred terminology — use these terms consistently |
| [REQUIREMENT-EXAMPLES.md](./REQUIREMENT-EXAMPLES.md) | Completed examples showing what good looks like |

## Step 3: Know Your Categories

Check [TOPICS.md](../TOPICS.md) for your assigned categories. Each category
directory has a `README.md` with suggested topics and links to research files.

Browse the research material for your first category:

- `teams/<team>/<NN-category>/README.md` — what belongs in this category
- `research/topics/` — technical background briefs
- `research/blueprints/` — vendor reference architectures (read-only reference)

## Step 4: Write Your First Requirement

### With Claude Code

```text
/research-category training 01-network-topology
```

Pick a suggestion from the list, then:

```text
/write-requirement training 01-network-topology REQ-TRN-TOPO-001 "Pod scale-unit size"
/validate-requirement teams/training/01-network-topology/REQ-TRN-TOPO-001.md
commit and push
```

### Without Claude Code

```bash
cp standards/requirement-template.md \
   teams/training/01-network-topology/REQ-TRN-TOPO-001.md

# Edit the file — replace every placeholder with real content

python3 scripts/validate-requirement.py \
   teams/training/01-network-topology/REQ-TRN-TOPO-001.md

git add teams/training/01-network-topology/REQ-TRN-TOPO-001.md
git commit -m "Add pod scale-unit requirement"
git push
```

## Step 5: Understand the Project Design

Once you have your first requirement committed, read these to understand why the
project works the way it does:

| Guide | What It Explains |
|-------|-----------------|
| [WHY-REQUIREMENTS-AS-SEPARATE-FILES.md](./WHY-REQUIREMENTS-AS-SEPARATE-FILES.md) | Why one file per requirement (merge conflicts, AI context, validation, PDF) |
| [WHY-CLAUDE-CODE.md](./WHY-CLAUDE-CODE.md) | The research-write-validate cycle and the three slash commands |
| [WHY-PYTHON.md](./WHY-PYTHON.md) | What the Python scripts do and when to run them |

## What Happens Next

After your first requirement is committed, switch to
[CONTRIBUTING.md](../CONTRIBUTING.md) for the repeatable workflow. The cycle is:

1. `git pull`
2. Research your category
3. Write a requirement
4. Validate it
5. Commit and push
6. Repeat

## Repository Layout

```
requirements/
├── CONTRIBUTING.md         Day-to-day workflow
├── TOPICS.md               Student category assignments
├── TLDR.md                 Shortest possible reference
├── guides/                 Setup and workflow guides
├── standards/              Template, style guide, glossary
├── research/               Technical background and topic briefs
├── teams/
│   ├── inferencing/        Inferencing team requirements
│   └── training/           Training team requirements
├── scripts/                Validation, build, and progress tools
├── examples/               Example outputs including PDF
└── output/                 Generated files (gitignored)
```

## 20 Requirement Categories

Both teams share the same category structure:

| # | Category | Code | Focus |
|---|----------|------|-------|
| 01 | Network Topology | TOPO | Architecture, pods, rails, scale units |
| 02 | GPU Interconnect | GPU | Backend GPU-to-GPU communication |
| 03 | Spine-Leaf Architecture | SL | Tiering, fan-out, super-spine |
| 04 | Switching Fabric | SF | Forwarding, latency, port density |
| 05 | Routing Protocols | RT | Underlay and overlay control plane |
| 06 | Load Balancing | LB | ECMP, adaptive routing |
| 07 | Quality of Service | QOS | Traffic classes, prioritization |
| 08 | Congestion Management | CG | ECN, PFC, buffer management |
| 09 | RDMA Transport | RDMA | Lossless transport behavior |
| 10 | Network Security | SEC | Segmentation, access control |
| 11 | Out-of-Band Management | OOB | Dedicated management access |
| 12 | Monitoring and Telemetry | MON | Observability, alerting |
| 13 | Cabling and Optics | CAB | Optics, media, reach |
| 14 | Power and Cooling | PWR | Equipment power and thermal |
| 15 | High Availability | HA | Resilience, redundancy |
| 16 | Network Automation | AUTO | Provisioning, IaC |
| 17 | IP Addressing | IP | Addressing, subnetting, IPAM |
| 18 | Storage Networking | STOR | Checkpoint, model, storage traffic |
| 19 | External Connectivity | EXT | WAN, DCI, internet |
| 20 | Performance Testing | PERF | Acceptance testing, benchmarks |

## Where to Get Help

| Topic | Guide |
|-------|-------|
| Day-to-day workflow | [CONTRIBUTING.md](../CONTRIBUTING.md) |
| Git commands | [GIT-QUICKSTART.md](./GIT-QUICKSTART.md) |
| Text editors | [EDITING-FILES-ON-UBUNTU.md](./EDITING-FILES-ON-UBUNTU.md) |
| Python setup | [PYTHON-SETUP.md](./PYTHON-SETUP.md) |
| Node.js setup | [NODEJS-SETUP.md](./NODEJS-SETUP.md) |
| Claude Code | [CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md) |
| Claude Code workflow | [WHY-CLAUDE-CODE.md](./WHY-CLAUDE-CODE.md) |
| Full LLM workflow | [LLM-WORKFLOW.md](./LLM-WORKFLOW.md) |
| Working without an LLM | [WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md) |
| Writing rules | [writing-style-guide.md](../standards/writing-style-guide.md) |
| Requirement template | [requirement-template.md](../standards/requirement-template.md) |
| Compiling the PDF | [LATEX-PDF-SETUP.md](./LATEX-PDF-SETUP.md) |
| Script documentation | [scripts/README.md](../scripts/README.md) |
| Common questions | [FAQ.md](./FAQ.md) |
