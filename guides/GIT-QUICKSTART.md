# Git Quick-Start for Students New to Git

This guide is only for the git commands you need in this repository.

For the full writing workflow, use [CONTRIBUTING.md](../CONTRIBUTING.md). For first-day
setup and project context, use [ONBOARDING.md](./ONBOARDING.md).

## The Workflow This Repository Uses

- everyone works directly on `main`
- pull before you start work
- stay in your assigned category directories
- keep commits small

## One-Time Setup

### 1. Install Git

- Windows: install [Git for Windows](https://git-scm.com/install/windows.html) and use **Git Bash**
- macOS: run `xcode-select --install`
- Linux: install `git` with your package manager

If you are on Windows, do the rest of this guide in **Git Bash**, not Command Prompt.

### 2. Clone the Repository

```bash
git clone <repository-url>
cd requirements
```

### 3. Set Your Git Identity

```bash
git config --global user.name "Your Full Name"
git config --global user.email "yourname@smu.edu"
git config --global pull.rebase true
```

That last line makes `git pull` behave the way this repository expects.

## The Commands You Will Use Most

```bash
git pull
git status
git add path/to/file.md
git commit -m "Describe your change"
git push
```

- `git pull` gets the latest changes before you start
- `git status` shows what changed
- `git add <file>` stages only the file you intend to commit
- `git commit -m "..."` creates the commit
- `git push` sends it to the shared repository

Do not use `git add .` unless you have checked every changed file.

## Normal Work Session

```bash
cd requirements
git pull

cp standards/requirement-template.md \
  teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md

# edit the file

python3 scripts/validate-requirement.py \
  teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md

git status
git add teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md
git commit -m "Add inferencing telemetry export requirement"
git push
```

## If `git push` Is Rejected

Someone else pushed first. Pull their changes, then push again.

```bash
git pull --rebase
git push
```

## If a Conflict Happens

1. Run `git pull --rebase`
2. Open the file git reports as conflicted
3. Look for lines starting with `<<<<<<<`, `=======`, and `>>>>>>>`
4. Keep the correct content and delete the conflict markers
5. Stage the fixed file with `git add <file>`
6. Run `git rebase --continue`
7. Push again

Conflicts should be uncommon if everyone stays in assigned directories and avoids
editing another student's requirement file.

## Two Useful Extra Commands

```bash
git diff
git restore path/to/file.md
```

- `git diff` shows uncommitted changes
- `git restore <file>` throws away uncommitted edits to one file

Use `git restore` only if you are sure you want to discard your local edits.

## More Help

- [GitHub Docs: Set up Git](https://docs.github.com/en/get-started/git-basics/set-up-git)
- [GitHub Docs: Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [GitHub Docs: Caching your GitHub credentials in Git](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git)
- [Pro Git: First-Time Git Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup.html)
