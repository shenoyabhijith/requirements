# Git Quick-Start for Students New to Git

This guide covers only what you need for this project. No branches, no merge
requests — just the basics.

---

## One-Time Setup

### 1. Install Git

- **Windows:** Download from https://git-scm.com/download/win (use Git Bash)
- **Mac:** Run `xcode-select --install` in Terminal
- **Linux:** `sudo apt install git` or `sudo dnf install git`

### 2. Clone the Repository

```bash
git clone <repository-url>
cd requirements
```

### 3. Configure Your Identity

```bash
git config user.name "Your Full Name"
git config user.email "yourname@smu.edu"
```

---

## The 5 Commands You Need

### 1. `git pull` — Get the latest changes

**Run this EVERY TIME before you start working.**

```bash
git pull
```

This downloads everyone else's changes. If you skip this step, you may run into
conflicts when you try to push.

### 2. `git status` — See what changed

```bash
git status
```

Shows you:
- Files you modified (red = not staged)
- Files ready to commit (green = staged)
- New files git doesn't know about yet

### 3. `git add` — Stage files for commit

```bash
# Stage a specific file
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md

# Stage all files in a directory
git add teams/training/09-rdma-transport/
```

**Only stage YOUR files.** Don't use `git add .` unless you're sure.

### 4. `git commit` — Save a snapshot

```bash
git commit -m "Add RDMA lossless transport requirement"
```

Write a short, clear message describing what you did. Good examples:
- "Add spine switch port density requirement"
- "Update QoS requirement with specific bandwidth thresholds"
- "Fix vendor-specific language in REQ-INF-SF-001"

### 5. `git push` — Send to the shared repository

```bash
git push
```

If this fails with "rejected," it means someone else pushed while you were working:

```bash
git pull --rebase
git push
```

---

## Complete Workflow Example

```bash
# Start of work session
cd requirements
git pull

# Create a new requirement (copy the template)
cp standards/requirement-template.md teams/training/07-quality-of-service/REQ-TRN-QOS-001.md

# Edit the file with your editor of choice
code teams/training/07-quality-of-service/REQ-TRN-QOS-001.md    # VS Code
nano teams/training/07-quality-of-service/REQ-TRN-QOS-001.md    # Terminal editor

# Validate your work
python3 scripts/validate-requirement.py teams/training/07-quality-of-service/REQ-TRN-QOS-001.md

# Save and push
git add teams/training/07-quality-of-service/REQ-TRN-QOS-001.md
git commit -m "Add QoS traffic prioritization requirement for training"
git push
```

---

## Common Situations

### "I made a mistake in a file I haven't committed yet"

```bash
# Discard your changes and restore the last committed version
git checkout -- teams/training/07-quality-of-service/REQ-TRN-QOS-001.md
```

### "I want to see what I changed"

```bash
# See changes not yet staged
git diff

# See changes already staged
git diff --staged
```

### "Someone else changed a file I also changed"

This shouldn't happen if everyone works in their assigned categories. But if it does:

```bash
git pull --rebase
# If there's a conflict, git will tell you which file
# Open the file, look for <<<<<<< markers, fix them, then:
git add <fixed-file>
git rebase --continue
git push
```

### "I accidentally committed the wrong file"

Ask your professor or a teammate for help. Don't try to force-push.

---

## Key Terms

| Term | Meaning |
|------|---------|
| **Repository (repo)** | The shared project folder tracked by git |
| **Clone** | Download a copy of the repository to your computer |
| **Pull** | Download the latest changes from the shared repository |
| **Stage** | Mark a file to be included in your next commit |
| **Commit** | Save a snapshot of your staged changes (local only) |
| **Push** | Upload your commits to the shared repository |
| **Rebase** | Replay your commits on top of someone else's changes |
