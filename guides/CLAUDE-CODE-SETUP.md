# Claude Code Setup

Claude Code is Anthropic's command-line AI assistant. It reads the repository's
`CLAUDE.md` automatically, so it already knows the project structure, writing rules,
and quality gates. This makes it the fastest way to draft, review, and validate
requirements.

This guide covers installation only. For the full workflow (slash commands, prompts,
examples), see [LLM-WORKFLOW.md](./LLM-WORKFLOW.md).

## Prerequisites

- **Node.js 18 or later** — see [NODEJS-SETUP.md](./NODEJS-SETUP.md)
- **Python 3.12** — see [PYTHON-SETUP.md](./PYTHON-SETUP.md) (required for validation scripts)
- **Git** — see [GIT-QUICKSTART.md](./GIT-QUICKSTART.md)

## Official Resources

- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — official getting-started guide
- [Claude Code documentation](https://code.claude.com/docs/en/overview) — full reference docs
- [Claude Code authentication](https://code.claude.com/docs/en/authentication) — login and credential details
- [Claude Code product page](https://www.anthropic.com/claude-code) — overview and feature list
- [@anthropic-ai/claude-code on npm](https://www.npmjs.com/package/@anthropic-ai/claude-code) — npm package
- [Claude Pro pricing](https://claude.com/pricing) — subscription plans

## Step 1: Get an Anthropic Account

Claude Code requires a **Claude Pro** ($20/month) or **Claude Max** subscription.
No separate API key is needed — your subscription covers both the Claude web app
and Claude Code.

1. Go to [claude.com/pricing](https://claude.com/pricing).
2. Click the **Pro** plan (or Max if you want higher usage limits).
3. Create an account or log in with an existing account.
4. Enter payment details. The subscription starts immediately.

You will use this same account to authenticate Claude Code in the terminal.

## Step 2: Install Node.js

Claude Code requires Node.js 18 or later. If you do not have it, follow
[NODEJS-SETUP.md](./NODEJS-SETUP.md) first.

## Step 3: Install Claude Code

### Ubuntu / WSL (Recommended: Install Script)

The simplest method uses Anthropic's install script, which downloads a standalone
binary to `~/.local/bin`:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

After the script finishes, add `~/.local/bin` to your PATH if the installer did
not do it automatically:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Verify:

```bash
claude --version
```

**Note:** On a fresh Ubuntu 24.04 install, `curl` may not be present. Install it
first with `sudo apt install -y curl`.

### Ubuntu / WSL (Alternative: npm)

If you prefer installing via npm:

```bash
npm install -g @anthropic-ai/claude-code
claude --version
```

### macOS

```bash
# Option A: Install script
curl -fsSL https://claude.ai/install.sh | bash

# Option B: npm
npm install -g @anthropic-ai/claude-code

# Option C: Homebrew
brew install claude-code

# Verify
claude --version
```

### Windows

Open PowerShell, Command Prompt, or Git Bash:

```powershell
npm install -g @anthropic-ai/claude-code
claude --version
```

**Recommended:** Use Git Bash or WSL for the best experience on Windows. If using
WSL, follow the Ubuntu instructions above.

## Step 4: Log In for the First Time

Navigate to the repository root and start Claude Code:

```bash
cd ~/repo/requirements
claude
```

On first launch, Claude Code uses **OAuth via your browser** to authenticate:

1. Claude Code prints a login URL and attempts to open your browser automatically.
2. If the browser does not open (common on WSL or SSH sessions), **press `c`** to
   copy the URL, then paste it into a browser manually.
3. Log in with the same Claude account you created in Step 1.
4. Once you approve the login in the browser, Claude Code is authenticated.

You only need to log in once. Credentials are stored locally at
`~/.claude/.credentials.json` and persist across restarts.

**Important:** Do **not** set the `ANTHROPIC_API_KEY` environment variable unless
you specifically want pay-as-you-go API billing instead of your Pro subscription.
If that variable is set, Claude Code uses it instead of your subscription.

To log out later, type `/logout` inside Claude Code. To switch accounts, use `/login`.

Once authenticated, Claude Code reads `CLAUDE.md` and is ready to use.

### First Login on Ubuntu (Step-by-Step)

```bash
# 1. Open a terminal and navigate to the repo
cd ~/repo/requirements

# 2. Launch Claude Code
claude

# 3. Claude Code will display:
#    "To login, open this URL in your browser: https://claude.ai/..."
#    If the browser opens automatically, log in there.
#    If not, press 'c' to copy the URL, then open it in your browser.

# 4. Log in with your Claude Pro account credentials

# 5. Return to the terminal — Claude Code is now authenticated
#    You should see the Claude Code prompt ready for input

# 6. Test that it works
#    Type: /research-category training 01-network-topology
```

## Verify Everything Works

Run these checks to confirm your full setup:

```bash
# Claude Code is installed
claude --version

# Python validation scripts work
python3 scripts/build-package.py --validate-only

# Claude Code starts and reads the project
cd ~/repo/requirements
claude
```

Inside Claude Code, try:

```text
/research-category training 01-network-topology
```

If it reads the category README, research files, and presents suggestions, your
setup is complete.

## Updating

```bash
# Install script (re-run it)
curl -fsSL https://claude.ai/install.sh | bash

# npm
npm update -g @anthropic-ai/claude-code

# Homebrew
brew upgrade claude-code
```

## Available Slash Commands

These project-specific commands are available inside Claude Code:

| Command | Purpose |
|---------|---------|
| `/research-category` | Analyze a category for gaps and get suggested requirements |
| `/write-requirement` | Draft and write a complete requirement file |
| `/validate-requirement` | Run the quality gate and validation script |

For full usage details and examples, see [LLM-WORKFLOW.md](./LLM-WORKFLOW.md).

## Common Problems

**`claude: command not found`**
Close and reopen your terminal after `npm install -g`. If still missing, check that
npm's global bin directory is in your PATH:

```bash
npm config get prefix
# Add <prefix>/bin to your PATH if not already there
```

**Authentication fails**
Make sure you have a Claude Pro or Max subscription at [claude.com/pricing](https://claude.com/pricing).
If the browser login does not work, try copying the URL manually (press `c` in the
terminal). See the [authentication docs](https://code.claude.com/docs/en/authentication)
for troubleshooting.

**Browser does not open on WSL/SSH**
Press `c` when prompted to copy the login URL, then paste it into a browser on your
host machine. Complete the login there — the terminal will detect it automatically.

**`npm install -g` permission error**
Use nvm (see [NODEJS-SETUP.md](./NODEJS-SETUP.md)) or fix npm permissions per the
[npm docs](https://docs.npmjs.com/resolving-eacces-permissions-errors-when-installing-packages-globally).

**Claude Code does not read CLAUDE.md**
Make sure you start Claude Code from the repository root (`cd ~/repo/requirements`
then `claude`). It reads `CLAUDE.md` from the current working directory.
