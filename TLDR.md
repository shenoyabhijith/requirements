# TL;DR

This is the shortest version of what you need to do.

## First Day Only

1. Read [guides/ONBOARDING.md](./guides/ONBOARDING.md)
2. Set up Git: [guides/GIT-QUICKSTART.md](./guides/GIT-QUICKSTART.md)
3. Set up Python: [guides/PYTHON-SETUP.md](./guides/PYTHON-SETUP.md)
4. Read the writing rules: [standards/writing-style-guide.md](./standards/writing-style-guide.md)
5. Read the template: [standards/requirement-template.md](./standards/requirement-template.md)
6. Find your team path and category list: [teams](./teams)
7. Open the correct team page: [teams/inferencing](./teams/inferencing) or [teams/training](./teams/training)

## Every Time You Work

1. `git pull`
2. Go to your assigned team path and category directory
   Use [teams/inferencing](./teams/inferencing) for inferencing work or [teams/training](./teams/training) for training work.
3. If this is a new requirement, copy the template into that directory
4. Edit the file
5. Validate the file
6. Validate the package
7. Commit and push

```bash
git pull
cp standards/requirement-template.md teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md

# make sure this path matches your team and category
# use one unique file for each requirement
# edit the file

python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
python3 scripts/build-package.py --validate-only

git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Describe your change"
git push
```

## What You Are Actually Doing

- Write requirements in your assigned category directory under [teams](./teams)
- Start from the correct team path: [teams/inferencing](./teams/inferencing) or [teams/training](./teams/training)
- Use one requirement per file
- Follow the template exactly
- Keep the requirement statement vendor-neutral
- Use `SHALL`, `SHOULD`, or `MAY` correctly
- Include real numbers, units, and testable criteria

## Common Mistakes To Avoid

- Skipping `git pull`
- Editing another student's requirement file without coordinating first
- Leaving placeholder text in a file
- Using vendor product names in the requirement statement
- Committing without running the validator

## Claude Code Shortcut

If you use Claude Code, three slash commands handle the full workflow:

```text
/research-category training 08-congestion-management       # find gaps, get suggestions
/write-requirement training 08-congestion-management REQ-TRN-CG-001 "ECN threshold config"  # draft the file
/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-001.md              # validate and fix
```

See [CONTRIBUTING.md](./CONTRIBUTING.md) for details on each command.

## If You Need More Than This

- First-time setup: [guides/ONBOARDING.md](./guides/ONBOARDING.md)
- Day-to-day workflow: [CONTRIBUTING.md](./CONTRIBUTING.md)
- Team and category map: [teams](./teams)
- LLM help: [guides/LLM-WORKFLOW.md](./guides/LLM-WORKFLOW.md)
- Examples: [guides/REQUIREMENT-EXAMPLES.md](./guides/REQUIREMENT-EXAMPLES.md)
- See the assembled example package and PDF: [examples/README.md](./examples/README.md)
