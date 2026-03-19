# Python Setup on Ubuntu 24.04

You need Python to run the project's validation and build scripts. You do not need
to be a Python programmer — you just need a working install so the scripts run.

For an overview of what the scripts do and when to run them, see
[WHY-PYTHON.md](./WHY-PYTHON.md).

## Check If Python Is Already Installed

Ubuntu 24.04 ships with Python 3.12 pre-installed. Check first:

```bash
python3 --version
```

If you see `Python 3.12.x`, skip to [Create a Virtual Environment](#create-a-virtual-environment-optional-but-recommended).

## Install Python 3.12

If Python 3.12 is missing or you only have an older version:

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv
```

Verify:

```bash
python3.12 --version
```

If your system has multiple Python versions and `python3` points to something other
than 3.12, use `python3.12` explicitly in all commands below.

## Create a Virtual Environment (Optional but Recommended)

A virtual environment keeps the project isolated from your system Python. The
repository scripts use only the Python standard library (no extra packages), so a
venv is not strictly required — but it is good practice and prevents conflicts with
other Python projects on your machine.

### Create the venv

From the repository root:

```bash
cd ~/repo/requirements
python3 -m venv .venv
```

If `python3` is not 3.12, use the explicit version:

```bash
python3.12 -m venv .venv
```

### Activate the venv

```bash
source .venv/bin/activate
```

Your terminal prompt will show `(.venv)` when the environment is active:

```
(.venv) student@ubuntu:~/repo/requirements$
```

### Deactivate when done

```bash
deactivate
```

## Verify the Scripts Work

With or without a venv active, these commands should succeed from the repository
root:

```bash
# Validate a single requirement file
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md

# Validate the full package
python3 scripts/build-package.py --validate-only

# Build the complete package (Markdown, LaTeX, PDF, JSON)
python3 scripts/build-package.py
```

If all three commands run without errors, your Python setup is complete.

## Daily Use

If you created a venv, activate it whenever you open a new terminal for this
project:

```bash
cd ~/repo/requirements
source .venv/bin/activate
```

### Auto-Activate the venv in Your Shell (Optional)

If you want the venv to activate automatically every time you open a terminal, add
it to your `~/.bashrc`:

```bash
echo '' >> ~/.bashrc
echo '# Auto-activate Python venv for requirements project' >> ~/.bashrc
echo 'if [ -d "$HOME/repo/requirements/.venv" ]; then source "$HOME/repo/requirements/.venv/bin/activate"; fi' >> ~/.bashrc
```

Then reload your shell:

```bash
source ~/.bashrc
```

From now on, every new terminal session will activate the venv automatically. Your
prompt will show `(.venv)` to confirm it is active.

To remove this later, edit `~/.bashrc` and delete the lines you added.

If you did not create a venv, the scripts will work with your system Python
directly — no activation step needed.

## Common Problems

**`python3: command not found`**
Install Python: `sudo apt install -y python3.12`

**`No module named venv`**
Install the venv package: `sudo apt install -y python3.12-venv`

**`python3 --version` shows an older version (not 3.12)**
Use `python3.12` explicitly, or set up an alias:

```bash
echo 'alias python3=python3.12' >> ~/.bashrc
source ~/.bashrc
```

**Scripts fail with `ModuleNotFoundError`**
Make sure you are running from the repository root (`~/repo/requirements`), not
from inside `scripts/`. The scripts use relative paths to find project files.

**`Permission denied` when running `sudo apt install`**
You need administrator access. If you are in WSL, your user should have sudo
permissions by default. If not, ask the instructor.
