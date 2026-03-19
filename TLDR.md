# TL;DR

## First Time Setup

1. Watch the [Zoom overview video](./guides/ONBOARDING.md#zoom-overview-video)
2. Read [guides/ONBOARDING.md](./guides/ONBOARDING.md)
3. Set up your Ubuntu environment (WSL or VMware):
   - [Git](./guides/GIT-QUICKSTART.md)
   - [Text editor](./guides/EDITING-FILES-ON-UBUNTU.md)
   - [Python](./guides/PYTHON-SETUP.md)
   - [Node.js](./guides/NODEJS-SETUP.md)
   - [Claude Code](./guides/CLAUDE-CODE-SETUP.md)
4. Find your assigned categories in [TOPICS.md](./TOPICS.md)
5. See the [example PDF](./examples/requirements-package.pdf) for what the final package looks like

## Every Time You Work

### With Claude Code

```text
git pull
/research-category training 08-congestion-management
/write-requirement training 08-congestion-management REQ-TRN-CG-003 "PFC watchdog timer threshold"
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-003.md
commit and push
```

### Without Claude Code

```bash
git pull
cp standards/requirement-template.md teams/training/08-congestion-management/REQ-TRN-CG-003.md
# edit the file — follow the template exactly
python3 scripts/validate-requirement.py teams/training/08-congestion-management/REQ-TRN-CG-003.md
python3 scripts/build-package.py --validate-only
git add teams/training/08-congestion-management/REQ-TRN-CG-003.md
git commit -m "Add PFC watchdog timer requirement"
git push
```

## The Rules

- One requirement per file, one SHALL/SHOULD/MAY per requirement
- No vendor product names in the requirement statement
- Include measurable thresholds with units
- Use [glossary terms](./standards/glossary.md) consistently
- Validate before you push, pull before you start

## Where to Go for More

| Need | Guide |
|------|-------|
| First-day setup | [ONBOARDING.md](./guides/ONBOARDING.md) |
| Day-to-day workflow | [CONTRIBUTING.md](./CONTRIBUTING.md) |
| Your assigned categories | [TOPICS.md](./TOPICS.md) |
| Claude Code workflow | [LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md) |
| Working without an LLM | [WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./guides/WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md) |
| Writing rules and terminology | [writing-style-guide.md](./standards/writing-style-guide.md) |
| Requirement examples | [REQUIREMENT-EXAMPLES.md](./guides/REQUIREMENT-EXAMPLES.md) |
| Example PDF package | [requirements-package.pdf](./examples/requirements-package.pdf) |
