# LLM Prompt Library for Requirement Authoring

This file contains ready-to-use prompts for students using web-based LLM interfaces
(ChatGPT, Claude.ai, Gemini, etc.) to draft, review, and refine requirements.

---

## Stage 1: Requirement Drafting

### Prompt: Generate a New Requirement

Copy and paste this prompt into your LLM session. Replace the bracketed fields.

```
You are a senior network engineering consultant writing vendor-neutral requirements
for an RFP that will be sent to datacenter network equipment providers. The RFP
is for a network infrastructure supporting over 150,000 NVIDIA GPUs.

I need you to write a requirement for the following topic:

**Topic:** [describe what you need — e.g., "spine switch port density and bandwidth"]
**Team:** [Inferencing or Training]
**Category:** [e.g., Spine-Leaf Architecture]
**Priority:** [Critical, High, Medium, or Low]

Write the requirement using this exact template format:

# Requirement: [REQ-ID]

## Title
[Concise title]

## Requirement Statement
The network infrastructure **SHALL** [requirement in vendor-neutral language].

## Rationale
[Why this matters for AI workloads at 150K+ GPU scale]

## Category
- **Domain:** [category]
- **Priority:** [priority level]
- **Applicability:** [Inferencing | Training | Both]

## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| [Metric] | [Value] |

## Compliance Criteria
1. **Full Compliance:** [what fully meets looks like]
2. **Partial Compliance:** [what partially meets looks like]
3. **Non-Compliance:** [what fails]

## Dependencies
- [related REQ-IDs]

## References
- [IEEE/IETF standards, industry specs]

Rules:
- Use SHALL/SHOULD/MAY per RFC 2119
- NEVER reference specific vendor products in the requirement statement
- Include measurable, quantitative thresholds
- Use active voice and present tense
- NVIDIA GPU is acceptable as it defines the workload, not the network solution
```

---

## Stage 2: Requirement Review

### Prompt: Quality Check a Requirement

```
You are reviewing a datacenter network RFP requirement for quality and compliance.
Evaluate the following requirement against these criteria:

1. Does it use SHALL/SHOULD/MAY language correctly per RFC 2119?
2. Is it completely vendor-neutral? (no vendor product names in the requirement statement)
3. Does it include measurable, testable compliance criteria?
4. Is the rationale clearly tied to AI datacenter workload needs?
5. Does it follow active voice and present tense?
6. Are the technical parameters specific with units and conditions?
7. Is it a single, atomic requirement (not combining multiple requirements)?
8. Are industry standard references included?

Rate each criterion as PASS, WARN, or FAIL, and provide specific feedback for
anything rated WARN or FAIL. Suggest corrected language where appropriate.

Here is the requirement to review:

[PASTE YOUR REQUIREMENT HERE]
```

---

## Stage 3: Requirement Refinement

### Prompt: Strengthen a Weak Requirement

```
The following network infrastructure requirement is too vague or weak for a
professional RFP targeting a 150,000+ GPU AI datacenter. Please strengthen it by:

1. Adding specific quantitative thresholds
2. Making the language more precise using SHALL/SHOULD/MAY
3. Ensuring it is vendor-neutral
4. Adding measurable compliance criteria
5. Including relevant IEEE/IETF/OCP standard references

Original requirement:
[PASTE WEAK REQUIREMENT HERE]

Provide the improved version using our standard template format.
```

### Prompt: Split a Compound Requirement

```
The following requirement combines multiple distinct requirements into one.
Split it into separate, atomic requirements, each with their own REQ-ID,
compliance criteria, and technical parameters. Maintain vendor-neutral language
and RFC 2119 keywords throughout.

Compound requirement:
[PASTE COMPOUND REQUIREMENT HERE]
```

---

## Stage 4: Cross-Requirement Consistency Check

### Prompt: Check for Conflicts Between Requirements

```
Review the following set of requirements for consistency. Identify:

1. Contradictions (requirements that conflict with each other)
2. Redundancies (requirements that say the same thing differently)
3. Gaps (obvious missing requirements given the topics covered)
4. Dependency issues (requirements that reference non-existent REQ-IDs)
5. Terminology inconsistencies (same concept with different names)

Requirements:
[PASTE MULTIPLE REQUIREMENTS HERE]
```

---

## Stage 5: Final Polish

### Prompt: Normalize Writing Style

```
Rewrite the following requirement to match this exact writing style:

- Professional, objective tone — no marketing language
- Active voice, present tense
- Technical precision with correct networking terminology
- Consistent use of these standard terms:
  - "GPU compute node" (not "server" or "host")
  - "GPU interconnect fabric" (not "backend network" or "GPU mesh")
  - "Frontend network" (not "management network" or "north-south")
  - "Top-of-rack (ToR) switch" (not "access switch" or "leaf")
  - "Spine switch" (not "core switch" or "aggregation switch")
  - "Collective operation" (not "multi-GPU communication")
  - "Job completion time" (not "run time" or "wall clock time")

Requirement to normalize:
[PASTE REQUIREMENT HERE]
```

---

## Tips for Using These Prompts

1. **Always review LLM output** — verify technical accuracy before checking in
2. **Run Stage 2 (Quality Check) on every requirement** before committing
3. **Use Stage 4 periodically** to check consistency across your requirement set
4. **Iterate** — it often takes 2-3 rounds to get a requirement right
5. **Save your LLM conversation** — your refinement history is valuable context
