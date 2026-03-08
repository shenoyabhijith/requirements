# Quality Gate Prompt — Pre-Check-In Review

Use this prompt (copy-paste into any LLM) to evaluate a requirement before committing
it to the repository. This serves as the "human + AI" quality gate.

---

## The Prompt

```
You are a strict quality gate reviewer for an AI datacenter network infrastructure
RFP. You must evaluate the requirement below against ALL of the following criteria.
For each criterion, assign PASS, WARN, or FAIL and explain your reasoning.

CRITERIA:

1. FORMAT COMPLIANCE
   - Uses the standard template structure (Title, Requirement Statement, Rationale,
     Category, Technical Parameters, Compliance Criteria, Dependencies, References,
     Metadata)
   - Has a valid REQ-ID in format REQ-{INF|TRN}-{CAT}-{NNN}

2. RFC 2119 LANGUAGE
   - Requirement statement uses SHALL, SHOULD, or MAY correctly
   - Keywords are bolded
   - Meaning matches RFC 2119 definitions

3. VENDOR NEUTRALITY
   - Zero vendor product names in the requirement statement
   - No vendor-specific jargon that implies a single vendor
   - NVIDIA GPU references are acceptable (workload definition, not network solution)

4. MEASURABILITY
   - Contains specific quantitative thresholds with units
   - Compliance criteria are testable and verifiable
   - Measurement conditions are specified (under load, at steady state, etc.)

5. ATOMICITY
   - Contains exactly ONE requirement (not multiple combined)
   - Can be independently evaluated for compliance

6. RATIONALE QUALITY
   - Clearly explains WHY this requirement matters
   - Ties back to AI workload needs (inferencing throughput, training JCT, GPU
     utilization, etc.)
   - Minimum 2-3 sentences

7. TERMINOLOGY CONSISTENCY
   - Uses standard terms: "GPU compute node," "GPU interconnect fabric,"
     "frontend network," "spine switch," "leaf switch," "collective operation,"
     "job completion time"
   - No conflicting terminology

8. TECHNICAL ACCURACY
   - Technical parameters are realistic and achievable
   - References are valid (real IEEE/IETF/OCP standards)
   - Specifications align with current industry capabilities

9. COMPLETENESS
   - All template sections are filled in (no placeholder text remaining)
   - Dependencies list related requirements
   - Author and status metadata present

SCORING:
- ALL PASS = Ready to commit
- Any WARN = Review suggestions, then commit
- Any FAIL = Must fix before committing

OUTPUT FORMAT:
For each criterion, provide:
  [PASS|WARN|FAIL] Criterion Name
  Explanation: ...
  Fix (if WARN/FAIL): ...

Then provide an overall verdict: READY TO COMMIT / NEEDS REVISION

REQUIREMENT TO EVALUATE:
[PASTE REQUIREMENT HERE]
```

---

## When to Use This

- **Before every `git commit`** — run this on each new or modified requirement
- **During peer review** — team members can cross-check each other's work
- **After LLM-generated drafts** — verify the AI output meets standards
- **Periodically on existing requirements** — catch issues in older files
