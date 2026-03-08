# Student Onboarding Guide

## Welcome

Welcome to the SMU Network Engineering Special Topics project. Our goal is to produce
a professional-grade Request for Proposal (RFP) for network infrastructure supporting
over 150,000 NVIDIA GPUs. This document is your complete guide to getting started.

---

## The Big Picture

We are acting as **network engineering consultants** hired to define the requirements
for a massive AI datacenter network. Our deliverable is a vendor-neutral requirements
package that could be sent to providers like Cisco, Arista, Juniper, and NVIDIA for
competitive bids.

**Two teams, one document:**

| Team | Focus | Directory |
|------|-------|-----------|
| **Inferencing** (4 students) | Network for real-time AI inference serving | `teams/inferencing/` |
| **Training** (4 students) | Network for large-scale model training | `teams/training/` |

Each team writes requirements in the same format using the same templates. A build
script merges everything into a single professional RFP package.

**Key constraint:** Every requirement must be **vendor-neutral**. We describe what the
network must do — not which product to buy.

---

## Repository Layout

```
requirements/
├── CLAUDE.md                    # Instructions for Claude Code CLI users
├── AGENTS.md                    # Agent role definitions for CLI tools
├── guides/
│   └── ONBOARDING.md            # This file
├── research/
│   └── blueprints/              # Vendor reference architectures (read-only)
│       ├── nvidia/
│       ├── cisco/
│       ├── juniper/
│       └── arista/
├── standards/
│   ├── requirement-template.md  # THE template — use this for every requirement
│   ├── requirement-template.json# JSON alternative template
│   ├── requirement-schema.json  # JSON Schema for validation
│   ├── writing-style-guide.md   # Terminology, tone, and formatting rules
│   └── llm-prompts.md           # Ready-to-use prompts for LLM-assisted writing
├── scripts/
│   ├── build-package.py         # Builds the consolidated RFP document
│   └── validate-requirement.py  # Validates a single requirement file
├── teams/
│   ├── inferencing/             # Inferencing team requirements
│   │   ├── 01-network-topology/
│   │   ├── 02-gpu-interconnect/
│   │   ├── ...
│   │   └── 20-performance-testing/
│   └── training/                # Training team requirements
│       ├── 01-network-topology/
│       ├── 02-gpu-interconnect/
│       ├── ...
│       └── 20-performance-testing/
└── output/                      # Generated files (gitignored)
```

---

## Requirement Categories

Each team has 20 subdirectories, one per requirement category:

| # | Directory | Code | Description |
|---|-----------|------|-------------|
| 01 | network-topology | TOPO | Overall network architecture and topology design |
| 02 | gpu-interconnect | GPU | GPU-to-GPU communication fabric |
| 03 | spine-leaf-architecture | SL | Spine-leaf tier design, fan-out, scaling |
| 04 | switching-fabric | SF | Switch capabilities, forwarding performance |
| 05 | routing-protocols | RT | Routing protocol selection and configuration |
| 06 | load-balancing | LB | Traffic distribution, ECMP, adaptive routing |
| 07 | quality-of-service | QOS | QoS policies, traffic prioritization |
| 08 | congestion-management | CG | ECN, PFC, buffer management |
| 09 | rdma-transport | RDMA | RoCEv2, lossless Ethernet, RDMA NICs |
| 10 | network-security | SEC | Segmentation, ACLs, encryption, zero-trust |
| 11 | out-of-band-management | OOB | Management network, BMC, console access |
| 12 | monitoring-telemetry | MON | Streaming telemetry, sFlow, SNMP, dashboards |
| 13 | cabling-optics | CAB | Fiber types, transceiver specs, cable management |
| 14 | power-cooling | PWR | Switch power budgets, cooling requirements |
| 15 | high-availability | HA | Redundancy, failover, graceful restart |
| 16 | network-automation | AUTO | Provisioning, config management, IaC |
| 17 | ip-addressing | IP | Address planning, subnetting, IPAM |
| 18 | storage-networking | STOR | Storage fabric, NFS/GPFS/Lustre network needs |
| 19 | external-connectivity | EXT | WAN, internet, peering, inter-DC links |
| 20 | performance-testing | PERF | Acceptance testing, benchmarks, SLAs |

Your professor will assign each student specific categories. You will "own" your
categories and be responsible for all requirements within them.

---

## Git Workflow (Simple — No Branches)

We use a **single-branch workflow** on `main`. No branches. No merge requests.
Everyone pushes directly to `main`.

### First-Time Setup

```bash
# Clone the repository
git clone <repository-url>
cd requirements

# Configure your name and email (use your SMU email)
git config user.name "Your Name"
git config user.email "yourname@smu.edu"
```

### Daily Workflow

```bash
# 1. ALWAYS pull before starting work
git pull

# 2. Create or edit your requirement file
#    (use the template from standards/requirement-template.md)

# 3. Validate your requirement
python3 scripts/validate-requirement.py teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md

# 4. Stage your file
git add teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md

# 5. Commit with a descriptive message
git commit -m "Add switching fabric bisection bandwidth requirement"

# 6. Push to main
git push

# If push fails due to someone else's changes:
git pull --rebase
git push
```

### Golden Rules

1. **Always `git pull` before you start working**
2. **Only edit files in YOUR assigned categories** — this prevents conflicts
3. **Never edit someone else's requirement files** — talk to them first
4. **Commit early and often** — small commits are easier to manage
5. **Write descriptive commit messages** — "Add QoS requirement for training traffic" not "update"

### If Something Goes Wrong

```bash
# See what changed
git status
git diff

# Undo changes to a file you haven't committed yet
git checkout -- path/to/file.md

# If your push is rejected, just rebase and push again
git pull --rebase
git push
```

---

## Writing Your First Requirement

### Step 1: Copy the Template

```bash
# Copy the template to your category directory
cp standards/requirement-template.md \
   teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

### Step 2: Fill In the Template

Open the file and fill in every section. Key things to remember:

- **REQ-ID format:** `REQ-{INF|TRN}-{CAT}-{NNN}`
  - `INF` = Inferencing, `TRN` = Training
  - `CAT` = Category code (see table above)
  - `NNN` = Three-digit number (start at 001)

- **Use SHALL/SHOULD/MAY** in your requirement statement:
  - **SHALL** = mandatory, vendor must comply
  - **SHOULD** = strongly recommended
  - **MAY** = optional, nice-to-have

- **Be vendor-neutral:** Describe what the network must do, not which product to buy
  - Bad: "The Arista 7800R shall provide 400G ports"
  - Good: "The spine switch **SHALL** provide a minimum of 400 Gbps per port"

- **Be measurable:** Include numbers with units
  - Bad: "The network should have low latency"
  - Good: "End-to-end latency **SHALL NOT** exceed 5 microseconds"

### Step 3: Validate

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

Fix any errors or warnings before committing.

### Step 4: Commit and Push

```bash
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Add RDMA NIC minimum bandwidth requirement for training"
git push
```

---

## Using LLMs to Help Write Requirements

We encourage using AI tools to accelerate your work. Here's how:

### Web-Based LLMs (ChatGPT, Claude.ai, Gemini)

1. Open `standards/llm-prompts.md` — it has ready-to-use prompts
2. Copy the appropriate prompt for your stage (drafting, reviewing, refining)
3. Paste it into your LLM session and follow the instructions
4. **Always review and verify** the LLM output before committing

### Claude Code (CLI)

1. The `CLAUDE.md` file in the repo root automatically loads project context
2. Claude Code will follow the template and style guide automatically
3. Ask it to write, review, or refine requirements — it knows the rules

### Codex / Other CLI Tools

1. The `AGENTS.md` file defines agent roles for different tasks
2. Use the `requirement-author` role when writing new requirements
3. Use the `requirement-reviewer` role to check your work

### LLM Workflow Stages

| Stage | What to Do | Prompt to Use |
|-------|-----------|---------------|
| **1. Draft** | Generate initial requirement | "Generate a New Requirement" from llm-prompts.md |
| **2. Review** | Quality-check against our standards | "Quality Check a Requirement" from llm-prompts.md |
| **3. Refine** | Strengthen weak areas | "Strengthen a Weak Requirement" from llm-prompts.md |
| **4. Validate** | Run the automated checker | `python3 scripts/validate-requirement.py <file>` |
| **5. Cross-Check** | Check consistency with other requirements | "Check for Conflicts" from llm-prompts.md |
| **6. Commit** | Push to the repository | `git add`, `git commit`, `git push` |

---

## Building the Full Package

To see how all requirements look when assembled:

```bash
# Build everything
python3 scripts/build-package.py

# Build only your team's requirements
python3 scripts/build-package.py --team training

# Just validate without building
python3 scripts/build-package.py --validate-only

# Build only Markdown output
python3 scripts/build-package.py --format md
```

Output files appear in `output/` (gitignored):

- `requirements-package.md` — Full Markdown document
- `requirements-package.tex` — LaTeX source (compile with `pdflatex` for PDF)
- `requirements-index.json` — Machine-readable index
- `validation-report.md` — Quality gate results

---

## Research Materials

The `research/blueprints/` directory contains summarized reference architectures
from NVIDIA, Cisco, Juniper, and Arista. Use these as technical background when
writing requirements — but remember, your requirements must remain vendor-neutral.

The `research/rfp-best-practices/` directory contains guidance on writing
professional RFP requirements.

---

## Quick Reference Card

| Task | Command |
|------|---------|
| Pull latest changes | `git pull` |
| Validate a requirement | `python3 scripts/validate-requirement.py <file>` |
| Build full package | `python3 scripts/build-package.py` |
| See what you changed | `git diff` |
| Stage a file | `git add <file>` |
| Commit | `git commit -m "message"` |
| Push | `git push` |
| Copy template | `cp standards/requirement-template.md teams/<team>/<category>/REQ-<ID>.md` |

---

## Getting Help

- **Template questions:** Read `standards/requirement-template.md`
- **Writing style questions:** Read `standards/writing-style-guide.md`
- **LLM prompt help:** Read `standards/llm-prompts.md`
- **Git problems:** Ask your professor or a teammate
- **Technical content:** Check `research/blueprints/` for reference material
