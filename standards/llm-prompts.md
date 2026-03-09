# LLM Prompt Library for Requirement Authoring

These prompts are designed for ChatGPT, Claude.ai, Gemini, or any other web-based LLM.
Before using them, gather the local context first:

- your team
- your category
- the category README
- `standards/requirement-template.md`
- `standards/writing-style-guide.md`
- the relevant research summary or topic brief

## Stage 1: Draft a New Requirement

```text
You are a senior network engineering consultant drafting a vendor-neutral RFP
requirement for network infrastructure supporting more than 150,000 NVIDIA GPUs.

Use the exact structure from the template I provide. Do not invent new sections.
Write exactly one atomic requirement.

Context:
- Team: [Inferencing | Training]
- Category: [category name]
- Topic: [specific requirement topic]
- Priority: [Critical | High | Medium | Low]
- Relevant source material: [paste bullet points from local research]
- Related requirements or assumptions: [paste any known REQ-IDs or category assumptions]

Instructions:
- Use RFC 2119 language correctly
- Keep the requirement statement vendor-neutral
- Include measurable thresholds with units and conditions
- Make the rationale specific to inferencing, training, or both
- Add realistic compliance criteria
- List dependencies only if they are explicitly provided in the context
- If a needed fact is missing, state an assumption instead of inventing it

Output only the completed requirement in the repository template format.
```

## Stage 2: Quality Review

```text
You are acting as a strict quality gate reviewer for an AI datacenter network RFP.

Review the requirement below against these checks:

1. Template compliance
2. REQ-ID / filename / team / category consistency
3. Correct RFC 2119 usage
4. Vendor neutrality in the requirement statement
5. Atomicity
6. Quantitative thresholds, units, and measurement conditions
7. Rationale quality
8. Terminology consistency with the provided style guide terms
9. Dependency and reference quality
10. Placeholder text or unfinished sections

For each check, return PASS, WARN, or FAIL.
For every WARN or FAIL, give a concrete fix.

Requirement:
[PASTE REQUIREMENT HERE]
```

## Stage 3: Strengthen a Weak Requirement

```text
The requirement below is structurally complete but too weak for a professional RFP.
Rewrite it so it is specific, measurable, and defensible.

Requirements for the rewrite:
- preserve the same topic
- keep the statement atomic
- use vendor-neutral language
- add quantitative thresholds with units and conditions
- improve the rationale so it ties to AI workload behavior
- improve compliance criteria so they are objectively testable
- preserve only the dependencies that actually make sense

Weak requirement:
[PASTE REQUIREMENT HERE]
```

## Stage 4: Split a Compound Requirement

```text
Split the requirement below into separate atomic requirements.

Rules:
- one requirement per output file
- keep vendor-neutral language
- use RFC 2119 keywords correctly
- preserve only the content that belongs in each requirement
- if a threshold should differ between inferencing and training, note that explicitly

Compound requirement:
[PASTE REQUIREMENT HERE]
```

## Stage 5: Cross-Requirement Consistency Check

```text
Review the following set of requirements as one package segment.

Identify:
1. contradictions
2. duplicated topics
3. gaps in category coverage
4. mismatched thresholds
5. inconsistent terminology
6. dependency problems
7. places where inferencing and training assumptions should align but do not

Return your answer grouped by:
- conflicts
- redundancies
- gaps
- recommended edits

Requirements:
[PASTE MULTIPLE REQUIREMENTS HERE]
```

## Stage 6: Pre-Commit Validation Prompt

```text
You are performing a pre-commit check on a requirement for a graduate-level AI
datacenter network RFP repository.

Do not rewrite the requirement unless needed. First diagnose it.

Check:
- Does the file look ready to pass an automated validator?
- Is the statement atomic and measurable?
- Are there any vendor-specific names in the requirement statement?
- Are there any placeholder fragments left behind?
- Do the dependencies look real and relevant?
- Are the references credible and standards-oriented?
- Would a vendor know how to answer this requirement objectively?

Return:
- READY
- READY WITH CHANGES
- NOT READY

Then list the minimum edits required before commit.

Requirement:
[PASTE REQUIREMENT HERE]
```

## Stage 7: Normalize Writing Style

```text
Rewrite the requirement below so it matches this repository's style:

- objective, professional tone
- active voice
- consistent terminology
- no unnecessary adjectives
- explicit thresholds and conditions
- rationale tied to workload outcomes

Preserve the technical meaning while tightening the writing.

Requirement:
[PASTE REQUIREMENT HERE]
```

## Usage Notes

1. Never let the model invent a standard reference just to fill the section
2. Never let the model invent a dependency ID that does not exist
3. Always validate locally after pasting AI-generated content into a file
4. Use the category README so the model does not drift into adjacent topics

## How to Deliver These Prompts

See [guides/LLM-WORKFLOW.md](../guides/LLM-WORKFLOW.md) for step-by-step
instructions on using these prompts in:

- **Web-based LLMs** (Claude.ai, ChatGPT, Gemini) — paste the prompt and context files into the chat
- **Claude Code** (CLI) — ask Claude Code to read the files directly; it already knows the project via CLAUDE.md
- **Codex or other CLI agents** — reference the roles defined in AGENTS.md
