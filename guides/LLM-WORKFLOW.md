# LLM-Assisted Requirements Workflow

This guide defines a structured, multi-stage workflow for using LLMs to produce
high-quality, consistent requirements. Following these stages helps ensure that
every requirement meets our quality gates before being committed.

---

## Workflow Overview

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  Stage 1 │───>│  Stage 2 │───>│  Stage 3 │───>│  Stage 4 │───>│  Stage 5 │───>│  Stage 6 │
│  DRAFT   │    │  REVIEW  │    │  REFINE  │    │ VALIDATE │    │  CROSS-  │    │  COMMIT  │
│          │    │          │    │          │    │          │    │  CHECK   │    │          │
└──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
   LLM +           LLM             LLM           Script          LLM           git
   Human                                         + Human
```

---

## Stage 1: DRAFT — Generate Initial Requirement

**Who:** Student + LLM
**Goal:** Produce a first draft that follows the template

### For Web-Based LLM Users

1. Open `standards/llm-prompts.md`
2. Copy the "Generate a New Requirement" prompt
3. Fill in your topic, team, category, and priority
4. Paste into ChatGPT, Claude.ai, or Gemini
5. Copy the output into a new file: `teams/<team>/<category>/REQ-<ID>.md`

### For Claude Code Users

```bash
# Navigate to your category directory
cd teams/training/09-rdma-transport

# Ask Claude to draft a requirement
# Claude will automatically follow CLAUDE.md instructions
```

### For Codex Users

Reference the `requirement-author` role in `AGENTS.md` and provide your topic.

### Tips
- Start with what you know — describe the problem before asking for the requirement
- Provide context: "This is for a 150,000 GPU training cluster using RoCEv2"
- Ask for 2-3 options and pick the best one
- Don't accept the first draft blindly

---

## Stage 2: REVIEW — Quality Check

**Who:** LLM (as reviewer)
**Goal:** Identify issues before you invest time in refinement

1. Use the "Quality Check a Requirement" prompt from `standards/llm-prompts.md`
   OR use the comprehensive quality gate from `standards/quality-gate-prompt.md`
2. Paste your Stage 1 draft
3. Review the PASS/WARN/FAIL results

Common issues caught at this stage:
- Vendor-specific language that slipped in
- Missing quantitative thresholds
- Weak or vague compliance criteria
- Missing RFC 2119 keywords

---

## Stage 3: REFINE — Fix and Strengthen

**Who:** Student + LLM
**Goal:** Address all WARN and FAIL items from Stage 2

1. Use the "Strengthen a Weak Requirement" prompt if the requirement needs
   significant rework
2. Use the "Split a Compound Requirement" prompt if you combined multiple
   requirements into one
3. Use the "Normalize Writing Style" prompt to align terminology

### Key Refinement Areas
- Add specific numbers: bandwidth in Gbps/Tbps, latency in microseconds, loss rates
- Specify measurement conditions: "under full load," "at steady state"
- Strengthen compliance criteria: how would you actually test this?
- Add standards references: IEEE 802.x, IETF RFCs, OCP specifications

---

## Stage 4: VALIDATE — Automated Quality Gate

**Who:** Script (automated)
**Goal:** Catch structural issues the LLM might miss

```bash
python3 scripts/validate-requirement.py teams/<team>/<category>/REQ-<ID>.md
```

The validator checks:
- REQ-ID format
- Required sections present
- RFC 2119 keywords used
- No vendor names in requirement statement
- Quantitative thresholds present
- Metadata completeness

**Fix any FAIL items before proceeding.** WARN items should be reviewed but
may be acceptable.

---

## Stage 5: CROSS-CHECK — Consistency Review

**Who:** LLM (periodically, not every commit)
**Goal:** Ensure your requirements are consistent with the broader package

Do this when:
- You've written 3+ requirements in a category
- You're nearing completion of your assigned categories
- Before the final package build

1. Use the "Check for Conflicts Between Requirements" prompt
2. Paste all requirements from your category (or ask teammates for theirs)
3. Look for contradictions, redundancies, and gaps

---

## Stage 6: COMMIT — Push to Repository

**Who:** Student
**Goal:** Get your validated requirement into the shared repository

```bash
git pull                          # Always pull first
git add teams/<team>/<category>/REQ-<ID>.md
git commit -m "Add <brief description of requirement>"
git push
```

---

## Stage Completion Checklist

Before marking a requirement as "Final" status, verify:

- [ ] **Stage 1:** Draft follows the template structure
- [ ] **Stage 2:** LLM review shows no FAIL items
- [ ] **Stage 3:** All WARN items addressed or accepted
- [ ] **Stage 4:** `validate-requirement.py` reports PASS
- [ ] **Stage 5:** No conflicts with related requirements
- [ ] **Stage 6:** Successfully pushed to main

---

## LLM Tool Comparison

| Feature | ChatGPT / Claude.ai / Gemini | Claude Code CLI | Codex CLI |
|---------|------------------------------|-----------------|-----------|
| Template awareness | Manual (copy prompts) | Automatic (reads CLAUDE.md) | Via AGENTS.md |
| File creation | Copy-paste output | Direct file writes | Direct file writes |
| Validation | Manual script run | Can run scripts | Can run scripts |
| Research access | Web browsing | Web search + local files | Local files |
| Best for | Drafting and reviewing | Full workflow automation | Code-heavy tasks |

---

## Anti-Patterns to Avoid

1. **Copy-paste without review** — Always read and verify LLM output
2. **Skipping validation** — The script catches things LLMs miss
3. **One-shot drafting** — Plan on 2-3 iterations minimum
4. **Working in isolation** — Cross-check with teammates periodically
5. **Ignoring warnings** — WARN items often become FAIL items in the final review
6. **Vendor-specific thinking** — Think about capabilities, not products
