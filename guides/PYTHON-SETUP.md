# Python Environment Setup

You need Python in this repository because the project uses local scripts to:

- validate one requirement file before commit
- validate the full package before push
- build the assembled requirements package
- generate progress and reporting outputs

You do not need to be a Python programmer for this course, but you do need a working
Python environment so you can run the required repository checks.

This guide includes setup directions for:

- Windows
- macOS
- Linux / WSL

## What Version To Use

Use **Python 3.12** if possible. The repository scripts use only the Python standard
library, so there are no extra Python packages to install.

Check your version:

```bash
python3 --version
```

On Windows, use:

```powershell
python --version
```

If Python is missing or the version is not 3.12, follow the setup steps for your
platform below.

## What You Need To Run Successfully

These commands should work on your machine before you start contributing:

```bash
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
python3 scripts/build-package.py
```

On Windows, `python` may be the correct command instead of `python3`.

## Windows

1. Install [Python 3.12 from python.org](https://www.python.org/downloads/release/python-3129/).
2. During installation, check **Add python.exe to PATH**.
3. Open a new terminal and verify:

```powershell
python --version
```

4. In the repository root, create a virtual environment:

```powershell
python -m venv .venv
```

5. Activate it:

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Command Prompt:

```cmd
.\.venv\Scripts\activate.bat
```

Git Bash:

```bash
source .venv/Scripts/activate
```

6. Verify the repository scripts run:

```powershell
python scripts/build-package.py --validate-only
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## macOS

1. Install Python 3.12:

```bash
brew install python@3.12
```

If you do not use Homebrew, install Python 3.12 from
[python.org](https://www.python.org/downloads/release/python-3129/).

2. Verify:

```bash
python3 --version
```

3. In the repository root, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Verify the repository scripts run:

```bash
python3 scripts/build-package.py --validate-only
```

## Linux / WSL

1. Install Python 3.12 and `venv`:

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

If your distro does not provide Python 3.12 by default, install the closest available
Python 3 version or add the appropriate repository for your distribution.

2. Verify:

```bash
python3 --version
```

If `python3` is not 3.12, use `python3.12` explicitly in the next step.

3. In the repository root, create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

4. Verify the repository scripts run:

```bash
python3 scripts/build-package.py --validate-only
```

## Daily Use

You create the virtual environment once. After that, activate it whenever you open a
new terminal for this project.

| Platform | Command |
|----------|---------|
| macOS / Linux / WSL | `source .venv/bin/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.\.venv\Scripts\activate.bat` |
| Windows Git Bash | `source .venv/Scripts/activate` |

Your prompt will usually show `(.venv)` when it is active.

To leave the environment:

```bash
deactivate
```

## Common Problems

**`python3: command not found` on Windows**  
Use `python` instead of `python3`.

**`No module named venv` on Linux**  
Install the venv package, such as `python3.12-venv`.

**PowerShell will not activate the environment**  
Run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**The scripts fail even though Python is installed**  
Make sure you are running commands from the repository root, not from inside
`scripts/`.
