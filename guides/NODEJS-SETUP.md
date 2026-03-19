# Node.js Setup

You need Node.js in this repository because **Claude Code** (the recommended AI
assistant for this project) is distributed as an npm package. If you are not using
Claude Code, you can skip this guide.

This guide includes setup directions for:

- Windows
- macOS
- Linux / WSL

## What Version To Use

Use **Node.js 22 LTS** or later. Check your version:

```bash
node --version
```

If Node.js is missing or the version is below 18, follow the setup steps for your
platform below.

## Official Resources

- [Node.js Downloads](https://nodejs.org/en/download) — official installers for all platforms
- [nvm (Node Version Manager)](https://github.com/nvm-sh/nvm) — manage multiple Node.js versions on macOS/Linux/WSL
- [nvm-windows](https://github.com/coreybutler/nvm-windows) — nvm equivalent for Windows
- [Homebrew node formula](https://formulae.brew.sh/formula/node) — macOS Homebrew package

## Windows

### Option A: Official Installer

1. Download Node.js 22 LTS from [nodejs.org/en/download](https://nodejs.org/en/download).
2. Run the installer. Check **Add to PATH** during installation.
3. Open a new terminal and verify:

```powershell
node --version
npm --version
```

### Option B: nvm-windows

If you need to manage multiple Node.js versions:

1. Download and install [nvm-windows](https://github.com/coreybutler/nvm-windows/releases).
2. Open a new terminal:

```powershell
nvm install 22
nvm use 22
node --version
```

## macOS

### Option A: Homebrew

```bash
brew install node@22
node --version
```

If you do not use Homebrew, download the installer from
[nodejs.org/en/download](https://nodejs.org/en/download).

### Option B: nvm

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
source ~/.bashrc   # or ~/.zshrc on macOS
nvm install 22
node --version
```

## Linux / WSL

### Option A: NodeSource

```bash
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
node --version
```

### Option B: nvm

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
source ~/.bashrc
nvm install 22
node --version
```

## Verify

After installation, confirm both `node` and `npm` work:

```bash
node --version    # should be 22.x or later
npm --version     # should be 10.x or later
```

## Common Problems

**`node: command not found` after installing**
Close and reopen your terminal. The PATH update requires a new shell session.

**Permission errors with `npm install -g`**
On macOS/Linux, either use nvm (which installs to your home directory) or fix npm
permissions per the [npm docs](https://docs.npmjs.com/resolving-eacces-permissions-errors-when-installing-packages-globally).

**Multiple Node.js versions conflicting**
Use nvm to switch between versions: `nvm use 22`.
