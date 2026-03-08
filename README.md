# AI Datacenter Network Infrastructure — Requirements Package

**Course:** SMU Network Engineering Special Topics — Spring 2026
**Scope:** Vendor-neutral RFP requirements for network infrastructure supporting 150,000+ NVIDIA GPUs

## Teams

| Team | Focus | Students | Directory |
|------|-------|----------|-----------|
| Inferencing | Real-time AI inference serving network | 4 | `teams/inferencing/` |
| Training | Large-scale distributed model training network | 4 | `teams/training/` |

## Quick Start

1. Read the [Onboarding Guide](guides/ONBOARDING.md)
2. Review the [Writing Style Guide](standards/writing-style-guide.md)
3. Copy the [Requirement Template](standards/requirement-template.md)
4. Write, validate, commit, push

```bash
# Validate your requirement
python3 scripts/validate-requirement.py <your-file.md>

# Build the full package
python3 scripts/build-package.py
```

## Key Resources

| Resource | Location |
|----------|----------|
| Onboarding Guide | `guides/ONBOARDING.md` |
| Requirement Template | `standards/requirement-template.md` |
| Writing Style Guide | `standards/writing-style-guide.md` |
| LLM Prompts | `standards/llm-prompts.md` |
| Vendor Blueprints | `research/blueprints/` |
| RFP Best Practices | `research/rfp-best-practices/` |

## Workflow

1. `git pull`
2. Write or edit your requirement file
3. `python3 scripts/validate-requirement.py <file>`
4. `git add <file> && git commit -m "message" && git push`
