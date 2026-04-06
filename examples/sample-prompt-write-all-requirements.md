# Sample Prompt: Research and Write All Requirements for a Student

This is a ready-to-use prompt for a student to research, write, and document all
requirements across their assigned categories. Copy the prompt below and customize
the student name, email, category numbers, codes, and directory names.

This example is written for **jesus@smu.edu** who owns categories 10 (Network
Security, SEC) and 11 (Out-of-Band Management, OOB).

---

## Prompt

```
I am jesus@smu.edu. According to TOPICS.md, I own categories 10 (Network Security,
code SEC) and 11 (Out-of-Band Management, code OOB) for both inferencing and training
teams.

I need 10 requirements written in each of my 4 category directories (40 total):
- teams/inferencing/10-network-security/
- teams/inferencing/11-out-of-band-management/
- teams/training/10-network-security/
- teams/training/11-out-of-band-management/

### Step 1: Research all 4 categories

Run /research-category for each:
- /research-category inferencing 10-network-security
- /research-category inferencing 11-out-of-band-management
- /research-category training 10-network-security
- /research-category training 11-out-of-band-management

Use brave-search and exa research to improve ALL of the requirement ideas and scope
with current industry data. Verify specific technical thresholds (e.g., MACsec
line-rate encryption at 400G/800G, Redfish API versions, IPMI vs Redfish capabilities,
zero-trust microsegmentation standards, AAA protocol specs, console server port
density, management network bandwidth, certificate rotation intervals, etc.) before
finalizing the requirement list.

### Step 2: Plan all 40 requirements

Create a plan with exactly 10 requirements per category (40 total). For each
requirement, specify the REQ-ID, title, key threshold, and RFC 2119 keyword. Ensure:
- Training vs inferencing requirements are properly tailored (training emphasizes
  protecting long-running jobs and checkpoint integrity; inferencing emphasizes access
  control for multi-tenant serving and low-latency management response)
- No duplicates across categories — security requirements go in 10-network-security,
  management plane requirements go in 11-out-of-band-management
- Each requirement is atomic with measurable thresholds

### Step 3: Write all 40 requirements

After I approve the plan, execute /write-requirement for all 40 requirements in
batches of 4 (one per category in parallel).

### Step 4: Update documentation

After writing all requirements:
1. Update the README.md in each of my 4 category directories to reflect the themes,
   include training-vs-inferencing comparison tables, list all 10 requirements, and
   reference relevant research
2. Update or create research topic files in research/topics/ that other students can
   benefit from (e.g., expand network-security-zero-trust.md and oob-management.md
   with fact-checked details)
3. Cross-reference the updated research topics in other category READMEs where
   relevant (e.g., security topics are relevant to 09-rdma-transport,
   19-external-connectivity; OOB is relevant to 12-monitoring-telemetry,
   16-network-automation)
4. Update research/topics/README.md if any new topic files are created

### Step 5: Validate and commit

Run `python3 scripts/build-package.py --validate-only` to confirm all requirements
pass validation, then commit and push to main.
```

---

## How to Adapt This for Your Categories

1. Replace the student name, email, and category assignments from `TOPICS.md`
2. Replace the 4 directory paths with your own category directories
3. Replace the `/research-category` commands with your categories
4. In Step 1, replace the example technical thresholds with ones relevant to your
   categories (check the category README and research topics for starting points)
5. In Step 2, replace the training-vs-inferencing tailoring guidance with what
   matters for your categories
6. In Step 4, replace the cross-reference suggestions with categories that relate
   to yours (check the "Related Categories" section in your category READMEs)

## What This Prompt Produces

- **40 requirement files** (10 per category x 4 categories)
- **4 updated category READMEs** with requirement inventories, design themes, and
  training-vs-inferencing comparison tables
- **Updated research topic files** with fact-checked industry data
- **Cross-referenced research links** in other students' category READMEs
- **Validated and committed** to main
