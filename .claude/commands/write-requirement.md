# Write a Requirement

Draft and write a complete requirement file based on a topic, team, and category.

## Arguments

- **input**: $ARGUMENTS (format: `<team> <category-directory> <REQ-ID> "<topic description>"`, e.g., `training 08-congestion-management REQ-TRN-CG-001 "ECN marking threshold configuration"`)

## Instructions

You are drafting a single atomic requirement for the AI datacenter network RFP package.

### Step 1: Parse arguments

Extract team, category directory, REQ-ID, and topic description from the arguments.

Validate:
- Team is `training` or `inferencing`
- REQ-ID follows the pattern `REQ-{INF|TRN}-{CAT}-{NNN}`
- The REQ-ID prefix matches the team (INF for inferencing, TRN for training)

### Step 2: Read all context (in parallel)

1. `standards/requirement-template.md`
2. `standards/writing-style-guide.md`
3. `standards/glossary.md`
4. `teams/<team>/<category>/README.md`

### Step 3: Read existing requirements

Glob for `REQ-*.md` in `teams/<team>/<category>/` and read them to avoid duplication and to find dependencies.

### Step 4: Read relevant research

Read the research topic files referenced in the category README under "Relevant Research".

### Step 5: Check for duplicate REQ-IDs

Verify the requested REQ-ID does not already exist. If it does, suggest the next available number.

### Step 6: Draft the requirement

Write the requirement following the template exactly. Apply these rules:

- **Requirement Statement**: Exactly ONE RFC 2119 keyword (SHALL, SHOULD, or MAY) per requirement. The statement MUST contain only a single SHALL, SHOULD, or MAY — never two or more. If the topic needs multiple RFC 2119 statements, keep only the most important one and note the others as separate requirements the user can write later. Vendor-neutral — no product names. Include measurable thresholds with units and conditions.
- **Rationale**: 2-3 sentences connecting the requirement to workload outcomes (latency, throughput, GPU utilization, job completion time). Explain what degrades if the requirement is not met.
- **Category**: Domain from the template list, Priority (Critical/High/Medium/Low), Applicability matching the team.
- **Technical Parameters**: Table with 3-5 measurable parameters, each with units or conditions.
- **Compliance Criteria**: Full/Partial/Non-Compliance with testable evidence for each level.
- **Dependencies**: Real REQ-IDs from existing files, or `None`.
- **References**: IEEE/IETF/OCP standards. No invented references. Include relevant research file paths.
- **Author**: `Claude Code Draft`
- **Team**: The team name
- **Date Created / Last Updated**: Today's date (2026-03-13)
- **Status**: `Draft`

### Step 7: Write the file

Write the completed requirement to `teams/<team>/<category>/<REQ-ID>.md`.

### Step 8: Show the user what was written

Display the full path and a summary of the requirement. Ask if they want any adjustments before validation.

Then suggest the exact next step to validate the requirement, formatted as a ready-to-copy slash command:

```
/validate-requirement teams/<team>/<category>/<REQ-ID>.md
```

Use the actual team, category, and REQ-ID values from the file that was just written.
