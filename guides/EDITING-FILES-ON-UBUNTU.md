# Editing Files on Ubuntu

You will need to edit text files throughout this project — requirement files,
configuration files like `~/.bashrc`, and occasionally scripts. This guide covers
the most common ways to edit files on Ubuntu 24.04 (WSL or VMware).

## VS Code (Recommended)

Visual Studio Code is the easiest option, especially if you are using WSL. It gives
you a graphical editor with Markdown preview, syntax highlighting, and a built-in
terminal.

### Install VS Code on Windows (for WSL users)

1. Download and install VS Code from [code.visualstudio.com](https://code.visualstudio.com/).
2. Install the **WSL** extension (search "WSL" in the Extensions panel).
3. From your Ubuntu terminal, open any file or folder:

```bash
# Open the entire repository in VS Code
code ~/repo/requirements

# Open a single file
code ~/repo/requirements/guides/ONBOARDING.md
```

VS Code opens on Windows but edits files inside your WSL filesystem. Changes are
saved directly — no copying between Windows and Linux.

### Install VS Code on Ubuntu (VMware users)

```bash
sudo snap install code --classic
```

Then open files the same way:

```bash
code ~/repo/requirements
```

### Useful VS Code Features

- **Markdown preview:** Open a `.md` file, then press `Ctrl+Shift+V` to see the
  rendered Markdown side-by-side.
- **Built-in terminal:** Press `` Ctrl+` `` to open a terminal inside VS Code. You
  can run Git commands, validation scripts, and Claude Code from here.
- **File tree:** The left sidebar shows all project files. Click to open, right-click
  to rename or create new files.

## nano (Simple Terminal Editor)

nano is pre-installed on Ubuntu and is the easiest terminal-based editor. It shows
keyboard shortcuts at the bottom of the screen.

```bash
# Open a file
nano ~/repo/requirements/teams/training/01-network-topology/REQ-TRN-TOPO-001.md

# Edit your .bashrc
nano ~/.bashrc
```

### Basic nano Commands

| Shortcut | Action |
|----------|--------|
| `Ctrl+O` | Save the file (press Enter to confirm) |
| `Ctrl+X` | Exit nano |
| `Ctrl+K` | Cut the current line |
| `Ctrl+U` | Paste a cut line |
| `Ctrl+W` | Search for text |
| `Ctrl+G` | Show help |

### Example: Adding a Line to .bashrc

```bash
nano ~/.bashrc
```

1. Use the arrow keys to scroll to the bottom of the file.
2. Type the new line (e.g., `source "$HOME/repo/requirements/.venv/bin/activate"`).
3. Press `Ctrl+O` then `Enter` to save.
4. Press `Ctrl+X` to exit.
5. Run `source ~/.bashrc` to apply the changes.

## vim (Advanced Terminal Editor)

vim is powerful but has a steeper learning curve. Only use vim if you are already
comfortable with it.

A fresh Ubuntu 24.04 install may only have `vi` (a minimal version). To get the
full vim editor:

```bash
sudo apt install -y vim
```

Then open files with:

```bash
vim ~/.bashrc
```

### Survival Commands

| Key | Action |
|-----|--------|
| `i` | Enter insert mode (you can now type) |
| `Esc` | Exit insert mode |
| `:w` | Save |
| `:q` | Quit |
| `:wq` | Save and quit |
| `:q!` | Quit without saving |

## github.dev (Browser-Based)

If you do not want to install anything, press `.` (period) on any GitHub repository
page to open the **github.dev** editor. This gives you a VS Code-like experience
entirely in your browser. See
[WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md](./WHAT-IF-I-DONT-WANT-TO-USE-AN-LLM.md)
for details on using the GitHub web interface.

## Which Editor Should I Use?

| Situation | Recommended Editor |
|-----------|--------------------|
| General file editing, writing requirements | VS Code |
| Quick edits to config files like `.bashrc` | nano |
| You already know vim | vim |
| No local tools installed | github.dev in browser |

For this project, **VS Code is the best default**. It handles Markdown well, has a
built-in terminal for running scripts and Claude Code, and works seamlessly with
WSL.
