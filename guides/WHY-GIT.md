# Why Git?

This project uses Git and GitHub as the single source of truth for all requirement
files. If you have never used Git before, that is fine — the commands you need are
in [GIT-QUICKSTART.md](./GIT-QUICKSTART.md). This guide explains **why** we use Git
so the workflow makes sense before you start memorizing commands.

## The Problem Git Solves

Eight students are writing 120-200 requirement files in the same repository. Without
version control:

- There is no reliable way to know who changed what, or when
- Two students editing at the same time can silently overwrite each other's work
- There is no undo — a mistake can permanently destroy a file
- The instructor has no way to see contribution history or progress
- Assembling a final deliverable from emailed files or shared drives is chaotic

Git solves all of these problems by tracking every change, by every person, with a
full history that can be reviewed or rolled back at any time.

## Key Concepts

### Repository

The repository (repo) is the shared project folder, hosted on GitHub. Every student
has a local copy (clone) on their own machine. Changes flow between the local copy
and the shared copy on GitHub via `git push` and `git pull`.

### Commits

A commit is a snapshot of your changes with a message describing what you did. Each
commit records:

- Which files changed
- What the changes were (line by line)
- Who made the change
- When the change was made

Commits are permanent and reviewable. The instructor can see every commit in the
project history.

### Push and Pull

- `git push` sends your local commits to GitHub so everyone else can see them
- `git pull` downloads other students' commits to your local copy

The rule is simple: **always pull before you start working**. This ensures you have
the latest version of every file before you make changes.

### Merge Conflicts

A merge conflict happens when two people change the same lines of the same file at
the same time. Git cannot decide which version to keep, so it asks you to resolve
the conflict manually.

In this project, conflicts are rare because:

- Each requirement is its own file (see [WHY-REQUIREMENTS-AS-SEPARATE-FILES.md](./WHY-REQUIREMENTS-AS-SEPARATE-FILES.md))
- Each student owns specific category directories
- Two students almost never edit the same file

If a conflict does occur, [GIT-QUICKSTART.md](./GIT-QUICKSTART.md) has the steps
to resolve it.

## Why Not Google Docs or SharePoint?

A shared document or folder seems simpler at first, but breaks down for this project:

| Concern | Google Docs / SharePoint | Git + GitHub |
|---------|------------------------|--------------|
| Change history | Limited — "version history" is coarse-grained | Every commit is tracked with author, date, and diff |
| Concurrent editing | Works for prose, not for structured templates | Each file is independent — no conflicts across files |
| Automated validation | Not possible | Scripts run against files on disk and in CI |
| Package generation | Manual copy-paste assembly | Automated build from file tree to PDF |
| Accountability | Hard to attribute specific changes | `git log` and `git blame` show who wrote every line |
| Rollback | Restoring old versions is awkward | `git revert` or `git restore` undoes any change cleanly |
| Works with Claude Code | No — web editors are not a local filesystem | Yes — Claude Code reads and writes files directly |

## Why We Work on `main`

Many software projects use branches and pull requests. This project does not,
because:

- The workflow is simpler for students who are new to Git
- Category ownership prevents most conflicts without branches
- The overhead of creating, reviewing, and merging branches would slow down a class
  that needs to produce requirements quickly
- Pull requests add value when code review is needed before merging — here, the
  validation scripts and quality gate serve that role

The tradeoff is that broken commits reach `main` immediately. That is why the
project requires you to validate before every push:

```bash
python3 scripts/validate-requirement.py <your-file>
python3 scripts/build-package.py --validate-only
```

## What You Need to Know

You do not need to become a Git expert. The entire workflow for this project uses
six commands:

| Command | When to Use It |
|---------|---------------|
| `git pull` | Before starting any work |
| `git status` | To see what you have changed |
| `git add <file>` | To stage a file for commit |
| `git commit -m "..."` | To save your changes with a message |
| `git push` | To send your commits to GitHub |
| `git log --oneline -10` | To see recent commit history |

That is it. If you run into trouble, see [GIT-QUICKSTART.md](./GIT-QUICKSTART.md)
for step-by-step instructions, or ask the instructor.

## Getting Started

1. Install Git and clone the repo — see [GIT-QUICKSTART.md](./GIT-QUICKSTART.md)
2. Set your name and email in Git config
3. Run `git pull` before every work session
4. Validate before every push
