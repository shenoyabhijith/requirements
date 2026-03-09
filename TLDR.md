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

1. `git pull`
2. Go to your assigned team path and category directory
   Use `teams/inferencing/...` for inferencing work or `teams/training/...` for training work.
3. If this is a new requirement, copy the template into that directory
4. Edit the file
5. Validate the file
6. Validate the package
7. Commit and push

```bash
git pull
cp standards/requirement-template.md teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md

# edit the file

python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
python3 scripts/build-package.py --validate-only

git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Describe your change"
git push
```

## What You Are Actually Doing

- Write requirements in your assigned category directory under `teams/`
- Use one requirement per file
- Follow the template exactly
- Keep the requirement statement vendor-neutral
- Use `SHALL`, `SHOULD`, or `MAY` correctly
- Include real numbers, units, and testable criteria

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
