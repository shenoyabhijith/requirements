# Node.js Setup

You need Node.js in this repository because **Claude Code** (the recommended AI
assistant for this project) is distributed as an npm package. If you are not using
Claude Code, you can skip this guide.

## Check If Node.js Is Already Installed

```bash
node --version
```

If you see `v22.x.x` or later, skip to [Verify](#verify). Otherwise, follow the
setup steps below.

## Ubuntu 24.04 (WSL or VMware)

Most students will use this method. Pick one of the two options.

### Prerequisites

The install commands below use `curl`. On a fresh Ubuntu 24.04 install, curl may
not be present. Install it first:

```bash
sudo apt update
sudo apt install -y curl
```

### Option A: nvm (Recommended)

[nvm](https://github.com/nvm-sh/nvm) installs Node.js in your home directory, so
you never need `sudo` for npm commands. This avoids permission issues when
installing Claude Code.

```bash
# Install nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash

# Reload your shell
source ~/.bashrc

# Install Node.js 22 LTS
nvm install 22

# Verify
node --version
npm --version
```

### Option B: NodeSource

If you prefer a system-wide install:

```bash
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
node --version
npm --version
```

## macOS

```bash
# Homebrew
brew install node@22

# Or use nvm (same steps as Ubuntu above)
```

If you do not use Homebrew, download the installer from
[nodejs.org/en/download](https://nodejs.org/en/download).

## Verify

After installation, confirm both `node` and `npm` work:

```bash
node --version    # should be 22.x or later
npm --version     # should be 10.x or later
```

If both commands produce version numbers, you are ready to install Claude Code.
See [CLAUDE-CODE-SETUP.md](./CLAUDE-CODE-SETUP.md) for the next step.

## Official Resources

- [Node.js Downloads](https://nodejs.org/en/download) — official installers
- [nvm (Node Version Manager)](https://github.com/nvm-sh/nvm) — recommended for Ubuntu/WSL
- [Homebrew node formula](https://formulae.brew.sh/formula/node) — macOS

## Common Problems

**`node: command not found` after installing**
Close and reopen your terminal. The PATH update requires a new shell session. If
you used nvm, run `source ~/.bashrc` first.

**Permission errors with `npm install -g`**
Use nvm instead of the system install. nvm installs to your home directory, so
`npm install -g` works without `sudo`.

**`nvm: command not found`**
Run `source ~/.bashrc` (or `source ~/.zshrc` on macOS) after installing nvm. If
still missing, check that the nvm install script added lines to your shell config.

**Multiple Node.js versions conflicting**
Use nvm to switch: `nvm use 22`.
