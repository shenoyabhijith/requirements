# Python Environment Setup

You need Python for this repository because the project relies on local scripts to:

- validate individual requirement files before commit
- validate and build the full requirements package
- generate progress and reporting outputs for the team

In other words, Python is part of the repository workflow, not a separate coding
assignment. You do **not** need to be a Python programmer to work in this project,
but you do need a working Python environment so you can run the required checks and
build steps.

The repository scripts use only the Python standard library, so there are no
third-party packages to install. Everyone on the team should use **Python 3.12**
so that virtual environments and script behavior are consistent across all machines.

This guide includes separate setup directions for three platforms:

- **Windows**
- **macOS**
- **Linux / WSL**

## Why This Matters

If Python is not set up correctly, students will get blocked on basic repository
tasks such as:

- `python3 scripts/validate-requirement.py <file>`
- `python3 scripts/build-package.py --validate-only`
- `python3 scripts/build-package.py`

That means Python setup is one of the first-day prerequisites for participating in
the shared workflow.

## Check Your Python Version

Open a terminal and run:

```bash
python3 --version
```

You need **Python 3.12.x**. If you see a different version or a "command not
found" error, follow the installation steps for your platform below.

---

## Windows

### Install Python

1. Download **Python 3.12** from [python.org/downloads](https://www.python.org/downloads/release/python-3129/)
2. Run the installer. **Check "Add python.exe to PATH"** on the first screen
3. Click "Install Now"
4. Open a new terminal (PowerShell or Command Prompt) and verify:

```powershell
python --version
```

> **Note:** On Windows, use `python` instead of `python3`. If both work, either
> is fine.

### Create a Virtual Environment

Open a terminal in the repository root:

```powershell
cd path\to\requirements
python -m venv .venv
```

### Activate the Virtual Environment

**PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If you get an execution policy error, run this first:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Command Prompt:**

```cmd
.\.venv\Scripts\activate.bat
```

**Git Bash:**

```bash
source .venv/Scripts/activate
```

### Verify It Works

```powershell
python --version
python scripts/build-package.py --validate-only
```

---

## macOS

### Install Python

macOS may ship with an older Python. Install Python 3.12 with Homebrew:

```bash
brew install python@3.12
```

If you don't have Homebrew, install it first from [brew.sh](https://brew.sh), or
download Python 3.12 directly from [python.org](https://www.python.org/downloads/release/python-3129/).

Verify:

```bash
python3 --version
```

### Create a Virtual Environment

```bash
cd ~/repo/requirements
python3 -m venv .venv
```

### Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### Verify It Works

```bash
python3 --version
python3 scripts/build-package.py --validate-only
```

---

## Linux (Ubuntu / Debian / WSL)

### Install Python

Install Python 3.12 and the venv module:

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

If your distribution does not have Python 3.12 in its default repositories, add
the deadsnakes PPA first (Ubuntu/WSL):

```bash
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.12 python3.12-venv
```

Verify:

```bash
python3 --version
```

### Create a Virtual Environment

If `python3 --version` shows 3.12, use `python3`. Otherwise, use `python3.12`
explicitly:

```bash
cd ~/repo/requirements
python3.12 -m venv .venv
```

### Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### Verify It Works

```bash
python3 --version
python3 scripts/build-package.py --validate-only
```

---

## Daily Usage

You only create the virtual environment once. Each time you open a new terminal
to work on the project, activate it:

| Platform | Command |
|----------|---------|
| macOS / Linux / WSL | `source .venv/bin/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.\.venv\Scripts\activate.bat` |
| Git Bash (Windows) | `source .venv/Scripts/activate` |

Your prompt will show `(.venv)` when the environment is active. To deactivate:

```bash
deactivate
```

## Do I Really Need a Virtual Environment?

The scripts use only standard library modules, so they will run without a virtual
environment as long as you have Python 3.12. A virtual environment is recommended
because:

- It keeps your project isolated from system Python
- It prevents version conflicts with other projects
- It is standard practice for any Python project
- If we add dependencies later, the environment is already set up

## Troubleshooting

**`python3: command not found` (Windows)**
Use `python` instead of `python3`. Windows installers typically register `python`
without the `3` suffix.

**`No module named venv` (Linux)**
Install the venv package: `sudo apt install python3.12-venv`

**`python3 --version` shows a different version (e.g., 3.10)**
Your system default Python is not 3.12. Use `python3.12` explicitly to create
the venv. Once activated, `python3` inside the venv will be 3.12.

**PowerShell execution policy error**
Run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**Scripts run but show no output**
Make sure you are running from the repository root directory, not from inside
`scripts/`.

**`ModuleNotFoundError` for a standard library module**
Your Python installation may be incomplete. Reinstall Python or install the
missing package with your system package manager.
