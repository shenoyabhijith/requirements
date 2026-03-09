# Git Quick-Start for Students New to Git

This project uses a deliberately simple git workflow:

- one shared branch: `main`
- pull before you work
- edit only your assigned category directories
- commit small, clear changes

## One-Time Setup

### 1. Install Git

- Windows: install Git for Windows and use Git Bash
- macOS: run `xcode-select --install`
- Linux: install with your package manager

#### Windows-Only Quick Path

If you are using only Windows, follow this exact path:

1. Download Git for Windows from [git-scm.com/install/windows.html](https://git-scm.com/install/windows.html)
2. Run the installer and keep the default options unless you already know you need something different
3. Open **Git Bash** from the Start menu after installation
4. Verify Git is installed:

```bash
git --version
```

5. Set your name and email in Git:

```bash
git config --global user.name "Your Full Name"
git config --global user.email "yourname@smu.edu"
git config --global pull.rebase true
```

6. Use Git Bash for the commands in this guide

If you want screenshots and more detailed walkthroughs, these are the most useful
beginner-friendly guides:

- [GitHub Docs: Set up Git](https://docs.github.com/en/get-started/git-basics/set-up-git)
- [GitHub Docs: Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [GitHub Docs: Caching your GitHub credentials in Git](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git)
- [Pro Git: First-Time Git Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup.html)
- [Atlassian: Install Git](https://www.atlassian.com/git/tutorials/install-git)

### 2. Clone the Repository

```bash
git clone <repository-url>
cd requirements
```

### 3. Set Your Identity

```bash
git config user.name "Your Full Name"
git config user.email "yourname@smu.edu"
git config pull.rebase true
```

That last setting makes `git pull` behave the way this repository expects.

## The 5 Commands You Need

### 1. `git pull`

Run this every time before you start working.

```bash
git pull
```

### 2. `git status`

See which files changed.

```bash
git status
```

### 3. `git add`

Stage only the files you mean to commit.

```bash
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
```

Do not use `git add .` unless you have checked every changed file.

### 4. `git commit`

Save a local snapshot.

```bash
git commit -m "Add training RDMA packet loss requirement"
```

### 5. `git push`

Send your commit to the shared repository.

```bash
git push
```

## Complete Workflow Example

```bash
cd requirements
git pull

cp standards/requirement-template.md \
  teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md

python3 scripts/validate-requirement.py \
  teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md

git add teams/inferencing/12-monitoring-telemetry/REQ-INF-MON-001.md
git commit -m "Add inferencing telemetry export requirement"
git push
```

## If `git push` Is Rejected

Someone else pushed first. Bring their changes in, then push again.

```bash
git pull --rebase
git push
```

## If You Need to See What Changed

```bash
git diff
git diff --staged
```

## If You Want to Discard Uncommitted Changes

```bash
git restore teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md
```

Use this only for files you intentionally want to throw away.

## If a Conflict Happens

Conflicts should be rare if everyone stays in their assigned directories. If one
happens:

1. Run `git pull --rebase`
2. Open the file git reports as conflicted
3. Look for conflict markers like `<<<<<<<`
4. Keep the correct content and remove the markers
5. Stage the fixed file
6. Run `git rebase --continue`
7. Push again

## Habits That Keep `main` Safe

- Pull before starting work
- Do not edit someone else's requirement file without coordinating first
- Keep commits small
- Validate before commit
- Stage only the files you intend to push

## Terms You Will See

| Term | Meaning |
|------|---------|
| Repository | The shared project folder tracked by git |
| Clone | Download the repository to your computer |
| Pull | Bring down the latest changes |
| Stage | Mark a file for the next commit |
| Commit | Save a local snapshot |
| Push | Upload your commits to the shared repository |
| Rebase | Replay your work on top of newer changes |
