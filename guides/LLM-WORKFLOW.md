# LLM-Assisted Requirements Workflow

LLMs can make this project faster and more consistent, but only if you use them as
reviewable drafting assistants rather than as sources of truth.

## The 6 Stages

```text
Draft -> Review -> Refine -> Validate -> Cross-Check -> Commit
```

## Before You Ask an LLM for Help

Give it the right context packet:

1. your team and category
2. the exact template
3. the relevant category README
4. the style guide terminology
5. the key research facts or standards you want it to use

If you do not provide that context, the model will tend to invent structure,
thresholds, and terminology.

## Stage 1: Draft

Goal: produce a first draft that already fits the template.

Use:

- `standards/llm-prompts.md`
- `standards/requirement-template.md`
- the relevant research summary or topic brief

Ask the model to:

- stay vendor-neutral in the requirement statement
- use RFC 2119 language
- produce one atomic requirement
- include measurable thresholds with units
- state its assumptions

## Stage 2: Review

Goal: find weakness before you start polishing.

Use:

- `standards/quality-gate-prompt.md`
- the review prompts in `standards/llm-prompts.md`

Have the model score the requirement against:

- structure
- atomicity
- measurability
- vendor neutrality
- terminology consistency
- standards/reference quality

## Stage 3: Refine

Goal: fix every real issue identified in review.

Typical refinement work:

- replace vague adjectives with thresholds
- tighten rationale around workload impact
- split combined requirements into multiple files
- align terms with the glossary
- add dependencies and standards references

## Stage 4: Validate

Goal: catch structural and consistency issues automatically.

```bash
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
```

Do not skip this stage even if the LLM says the requirement is perfect.

## Stage 5: Cross-Check

Goal: make sure your requirement fits the package around it.

Do this when:

- your category has 3 or more requirements
- you are introducing a new threshold that other categories may depend on
- you are touching shared infrastructure topics
- your team is preparing for a milestone review

Cross-check for:

- duplicate requirements
- contradictory thresholds
- mismatched terminology
- missing dependencies
- inferencing/training divergence that should be explicit

## Stage 6: Commit

Goal: push clean work to `main`.

```bash
git pull
git add <file>
git commit -m "Describe the change"
git push
```

## Practical Rules for Students

- Never ask an LLM to “just write the whole category”
- Never accept a cited standard without checking it is real
- Never let a model invent a dependency ID
- Never paste vendor product names into the requirement statement
- Always keep your own engineering judgment in the loop

## Peer Review Workflow

Use this before major milestones:

1. Swap one category with a teammate
2. Run the quality gate prompt on each other's requirements
3. Mark issues as PASS, WARN, or FAIL
4. Fix FAIL items before new drafting starts

This catches consistency problems earlier than end-of-semester review.

## Best Tool for Each Task

| Task | Best Tool |
|------|-----------|
| quick draft from a prompt | ChatGPT / Claude.ai / Gemini |
| direct file editing and validation | Claude Code / Codex |
| package-wide conflict checking | local scripts plus LLM review |
| terminology normalization | `Normalize Writing Style` prompt |
| pre-check-in review | `standards/quality-gate-prompt.md` |

## Realistic Cadence

For most students, one solid requirement will take:

- 10-20 minutes of research review
- 10-15 minutes of drafting
- 5-10 minutes of LLM review/refinement
- 2-5 minutes of script validation and commit cleanup

That is why the project should move in small, frequent commits rather than large
dump uploads.
