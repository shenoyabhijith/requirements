# TL;DR

This is the shortest version of what you need to do.

## First Day Only

1. Read [guides/ONBOARDING.md](./guides/ONBOARDING.md)
2. Set up Git: [guides/GIT-QUICKSTART.md](./guides/GIT-QUICKSTART.md)
3. Set up Python: [guides/PYTHON-SETUP.md](./guides/PYTHON-SETUP.md)
4. Read the writing rules: [standards/writing-style-guide.md](./standards/writing-style-guide.md)
5. Read the template: [standards/requirement-template.md](./standards/requirement-template.md)
6. Find out which categories your team assigned you

## Every Time You Work

```bash
git pull
python3 scripts/validate-requirement.py <your-file.md>
python3 scripts/build-package.py --validate-only
git add <your-file.md>
git commit -m "Describe your change"
git push
```

## What You Are Actually Doing

- Write requirements in your assigned category directory under `teams/`
- Before starting a new requirement, copy [standards/requirement-template.md](./standards/requirement-template.md) into the correct directory
- Make sure you are in the correct team path before you start:
  `teams/inferencing/...` for inferencing work or `teams/training/...` for training work
- Use one requirement per file
- Follow the template exactly
- Keep the requirement statement vendor-neutral
- Use `SHALL`, `SHOULD`, or `MAY` correctly
- Include real numbers, units, and testable criteria

Example:

```bash
cp standards/requirement-template.md teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

## Do Not Do These Things

- Do not skip `git pull`
- Do not edit another student's requirement file without coordinating first
- Do not leave placeholder text in a file
- Do not use vendor product names in the requirement statement
- Do not commit without running the validator

## If You Need More Than This

- First-time setup: [guides/ONBOARDING.md](./guides/ONBOARDING.md)
- Day-to-day workflow: [CONTRIBUTING.md](./CONTRIBUTING.md)
- LLM help: [guides/LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md)
- Examples: [guides/REQUIREMENT-EXAMPLES.md](./guides/REQUIREMENT-EXAMPLES.md)
