# Python Environment Setup

The repository scripts use only the Python standard library — no third-party
packages to install. You just need Python 3.9 or newer and optionally a virtual
environment to keep things clean.

## Check Your Python Version

Open a terminal and run:

```bash
python3 --version
```

You need **Python 3.9 or newer**. If you see an older version or a "command not
found" error, follow the installation steps for your platform below.

---

## Windows

### Install Python

1. Download Python 3.12+ from [python.org/downloads](https://www.python.org/downloads/)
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
python scripts/validate-requirement.py --help
python scripts/build-package.py --validate-only
```

---

## macOS

### Install Python

macOS may ship with an older Python. Install a current version with Homebrew:

```bash
brew install python@3.12
```

If you don't have Homebrew, install it first from [brew.sh](https://brew.sh), or
download Python directly from [python.org/downloads](https://www.python.org/downloads/).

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
python3 scripts/validate-requirement.py --help
python3 scripts/build-package.py --validate-only
```

---

## Linux (Ubuntu / Debian / WSL)

### Install Python

Most distributions include Python 3. If not, or if the version is too old:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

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
python3 scripts/validate-requirement.py --help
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
environment as long as you have Python 3.9+. A virtual environment is recommended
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
Install the venv package: `sudo apt install python3-venv`

**PowerShell execution policy error**
Run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**Scripts run but show no output**
Make sure you are running from the repository root directory, not from inside
`scripts/`.

**`ModuleNotFoundError` for a standard library module**
Your Python installation may be incomplete. Reinstall Python or install the
missing package with your system package manager.
