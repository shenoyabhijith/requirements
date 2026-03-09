# AI Datacenter Network Requirements — Claude Code Instructions

## Project Context

This repository contains vendor-neutral RFP requirements for a network infrastructure
supporting 150,000+ NVIDIA GPUs. Two teams of 4 students each are writing requirements:

- **Inferencing Team** → `teams/inferencing/`
- **Training Team** → `teams/training/`

## Critical Rules

1. **Vendor Neutrality:** NEVER include vendor product names (Cisco Nexus, Arista EOS,
   Juniper QFX, etc.) in requirement statements. NVIDIA GPU references are acceptable
   since they define the workload, not the network solution.

2. **RFC 2119 Language:** All requirement statements MUST use SHALL/SHOULD/MAY keywords
   per RFC 2119.

3. **Template Compliance:** Every requirement file MUST follow the template in
   `standards/requirement-template.md`.

4. **File Naming:** Requirements must be named `REQ-{INF|TRN}-{CAT}-{NNN}.md` where
   CAT is the category code from `standards/writing-style-guide.md`.

5. **One Requirement Per File:** Each file contains exactly one atomic requirement.

6. **Measurable Criteria:** Include quantitative thresholds with units wherever possible.

## Workflow

- Students push directly to `main` — no branches or merge requests
- Each student owns specific requirement subcategories
- Run `python3 scripts/validate-requirement.py <file>` before committing
- Run `python3 scripts/build-package.py --validate-only` before pushing
- Run `python3 scripts/build-package.py` to generate the full package

## Before Helping a Student Write a Requirement

1. Read `standards/writing-style-guide.md` for terminology and conventions
2. Read `standards/requirement-template.md` for the required format
3. Read the local category `README.md` in the relevant `teams/` subdirectory
4. Check existing requirements in the relevant `teams/` subdirectory to avoid duplicates
5. Review `research/blueprints/` and `research/topics/` for technical reference material

## Quality Gate — Check Before Every Commit

Before suggesting a student commit their work, verify:

- [ ] Uses SHALL/SHOULD/MAY correctly
- [ ] Zero vendor product names in the requirement statement
- [ ] Has measurable compliance criteria
- [ ] Rationale is tied to AI workload needs (inferencing or training)
- [ ] Follows the template exactly
- [ ] REQ-ID format is correct
- [ ] No duplicate of an existing requirement
- [ ] Consistent terminology per the style guide glossary
- [ ] No placeholder text remains
- [ ] Filename, team, and category match the REQ-ID

## Directory Structure

```
teams/
  inferencing/          # Inferencing team requirements
    01-network-topology/
    02-gpu-interconnect/
    ...
  training/             # Training team requirements
    01-network-topology/
    02-gpu-interconnect/
    ...
standards/              # Templates, style guide, prompts
research/blueprints/    # Vendor reference architectures (read-only reference)
research/topics/        # Vendor-neutral topic briefs
scripts/                # Build, validation, and progress tools
output/                 # Generated packages (gitignored)
```

## Common Category Codes

TOPO, GPU, SL, SF, RT, LB, QOS, CG, RDMA, SEC, OOB, MON, CAB, PWR, HA, AUTO, IP, STOR, EXT, PERF
