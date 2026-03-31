# Git Quick-Start for Students New to Git

This guide is only for the git commands you need in this repository.

For the full writing workflow, use [CONTRIBUTING.md](../CONTRIBUTING.md). For first-day
setup and project context, use [ONBOARDING.md](./ONBOARDING.md).

## The Workflow This Repository Uses

- everyone works directly on `main`
- pull before you start work
- stay in your assigned category directories
- keep commits small

## Important: Use Ubuntu, Not Windows Directly

Claude Code does not run natively on Windows. Most students in this class will use
**Ubuntu 24.04** either through VMware Workstation or Windows WSL (Windows Subsystem
for Linux). All instructions in this guide and the rest of the project assume you
are working in an Ubuntu terminal.

**Do not install Git for Windows or try to run Claude Code from PowerShell or
Command Prompt.** It will not work and will cause confusion when you try to set up
the rest of the toolchain.

If you are on a Mac, the macOS instructions below will work fine — Claude Code runs
natively on macOS.

### Setting Up WSL (if you do not already have it)

If you are on Windows and do not have WSL installed:

1. Open PowerShell **as Administrator**
2. Run:

```powershell
wsl --install -d Ubuntu-24.04
```

3. Restart your computer when prompted
4. Open the **Ubuntu** app from the Start menu
5. Create a username and password when prompted
6. You are now in an Ubuntu terminal — do everything else from here

For VMware Workstation users, install Ubuntu 24.04 as a virtual machine and work
inside it.

## One-Time Setup

### 1. Install Git

#### Ubuntu 24.04 (WSL or VMware)

Git is usually pre-installed on Ubuntu 24.04. Check first:

```bash
git --version
```

If Git is not installed or you want to ensure you have the latest version:

```bash
sudo apt update
sudo apt install -y git
git --version
```

#### macOS

```bash
xcode-select --install
```

This installs the Apple Command Line Tools, which include Git. Verify with:

```bash
git --version
```

### 2. Set Up SSH Authentication

GitHub requires authentication to push changes. SSH keys are the simplest method —
you set them up once and never enter a password for Git operations.

#### Generate an SSH Key

```bash
ssh-keygen -t ed25519 -C "yourname@mail.smu.edu"
```

Press Enter to accept the default file location. You can leave the passphrase empty
or set one for extra security. This creates two files:

- `~/.ssh/id_ed25519` — your private key (never share this)
- `~/.ssh/id_ed25519.pub` — your public key (you will give this to GitHub)

#### Add the Key to GitHub

1. Copy your public key:

```bash
cat ~/.ssh/id_ed25519.pub
```

2. Select and copy the entire output line.
3. Go to [github.com/settings/keys](https://github.com/settings/keys) in your browser.
4. Click **New SSH key**.
5. Give it a title (e.g., "Ubuntu VM") and paste the key into the **Key** field.
6. Click **Add SSH key**.

See [GitHub's SSH key guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
if you need more detail.

#### Test the Connection

```bash
ssh -T git@github.com
```

You should see: `Hi <username>! You've successfully authenticated...`

### 3. Clone the Repository

Use the **SSH** URL (not HTTPS) when cloning:

```bash
mkdir -p ~/repo
cd ~/repo
git clone git@github.com:ltabrook/requirements.git
cd requirements
```

### 4. Set Your Git Identity

**You must do this before you can commit.** If you skip this step, Git will reject
your commits with `Author identity unknown` and `unable to auto-detect email address`.

```bash
git config --global user.name "Your Full Name"
git config --global user.email "yourname@mail.smu.edu"
git config --global pull.rebase true
```

Use your real name and your SMU email address. The last line makes `git pull` behave
the way this repository expects.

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

## Know Your Assigned Categories

Before you start writing, check [TOPICS.md](../TOPICS.md) to see which categories
you are responsible for. You should only create or edit requirement files in your
assigned category directories.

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
