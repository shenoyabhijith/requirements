# LLM-Assisted Requirements Workflow

LLMs can make this project faster and more consistent, but only if you use them as
reviewable drafting assistants rather than as sources of truth.

## The 6 Stages

```text
Draft -> Review -> Refine -> Validate -> Cross-Check -> Commit
```

## Before You Ask an LLM for Help

Give it the right context packet:

1. your team and category
2. the exact template
3. the relevant category README
4. the style guide terminology
5. the key research facts or standards you want it to use

If you do not provide that context, the model will tend to invent structure,
thresholds, and terminology.

---

## How to Start an LLM Session

The prompts in [`standards/llm-prompts.md`](../standards/llm-prompts.md) and [`standards/quality-gate-prompt.md`](../standards/quality-gate-prompt.md)
are the same regardless of tool. What changes is how you deliver the context.

### Option A: Web-Based LLM (Claude.ai, ChatGPT, Gemini)

In a web UI, **you** are responsible for pasting context into the chat window.
The model cannot read your local files, so you must copy and paste them.

#### Step-by-step: Drafting your first requirement

1. Open the files you need in your editor or terminal:
   - [`standards/requirement-template.md`](../standards/requirement-template.md)
   - [`standards/writing-style-guide.md`](../standards/writing-style-guide.md)
   - the category README (e.g., [`teams/training/09-rdma-transport/README.md`](../teams/training/09-rdma-transport/README.md))
   - the relevant research file (e.g., [`research/topics/lossless-ethernet.md`](../research/topics/lossless-ethernet.md))

2. Open your LLM web interface (claude.ai, chatgpt.com, etc.)

3. Paste the following as your **first message** (fill in the bracketed fields and
   paste the actual file contents where indicated):

```text
I am a graduate student writing vendor-neutral RFP requirements for an AI
datacenter network supporting 20,000 NVIDIA GPUs. I need your help drafting
a requirement. Here is the project context you need.

## My Assignment
- Team: Training
- Category: RDMA Transport (directory: teams/training/09-rdma-transport/)
- REQ-ID to use: REQ-TRN-RDMA-002
- Topic: maximum RDMA latency within a pod

## Requirement Template (use this structure exactly)

[paste the full contents of standards/requirement-template.md here]

## Writing Rules

[paste the full contents of standards/writing-style-guide.md here]

## Category Guidance

[paste the full contents of teams/training/09-rdma-transport/README.md here]

## Technical Background

[paste the relevant section from research/topics/lossless-ethernet.md
or research/blueprints/nvidia/README.md — whichever is most relevant]

## Instructions

Draft one atomic requirement using the template above. Follow these rules:
- Use RFC 2119 language (SHALL/SHOULD/MAY) in the requirement statement
- Keep the requirement statement vendor-neutral (no product names)
- Include measurable thresholds with units and conditions
- Make the rationale specific to distributed training workloads
- List dependencies only if I gave you real REQ-IDs above
- If a fact is missing, state an assumption rather than inventing it
- Output only the completed requirement file, nothing else
```

4. Review the output. If it looks good, copy it into a new file:
   `teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md`

5. To review it, paste the requirement back into the same chat along with the
   quality gate prompt from [`standards/quality-gate-prompt.md`](../standards/quality-gate-prompt.md):

```text
Now act as a strict quality gate reviewer. Evaluate the requirement I just
drafted using these criteria:

[paste the full contents of standards/quality-gate-prompt.md here]

Requirement to evaluate:

[paste the requirement you just generated]
```

6. Fix any WARN or FAIL items, then validate locally:

```bash
python3 scripts/validate-requirement.py teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

#### Tips for web-based LLM sessions

- **Start a new chat for each requirement** — old context gets stale
- **Paste the template and style guide every time** — the model forgets between sessions
- **Copy-paste is your bottleneck** — prepare your context files in advance
- **Save your chat URL** — you may want to revisit the reasoning later
- **Do not ask the model to generate 5 requirements at once** — one at a time produces better results

---

### Option B: Claude Code (CLI)

Claude Code is Anthropic's official command-line tool for working with Claude
directly in your terminal. It reads the repository's [`CLAUDE.md`](../CLAUDE.md)
automatically when it starts, so it already knows:

- the project structure
- vendor neutrality rules
- RFC 2119 requirements
- the quality gate checklist
- where templates and research live

This means you do **not** need to paste context — just tell Claude Code what
you want and point it to the right files.

#### Installing Claude Code

Claude Code requires **Node.js 18 or later**. You also need Python for the
validation scripts — see [PYTHON-SETUP.md](./PYTHON-SETUP.md) for that.

##### Ubuntu / WSL

```bash
# Install Node.js 18+ (if not already installed)
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs

# Install Claude Code globally
npm install -g @anthropic-ai/claude-code

# Verify
claude --version
```

If you prefer not to use the NodeSource script, install Node.js via your
distro's package manager or [nvm](https://github.com/nvm-sh/nvm):

```bash
# Alternative: install via nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
source ~/.bashrc
nvm install 22
npm install -g @anthropic-ai/claude-code
```

##### macOS

```bash
# Install Node.js via Homebrew (if not already installed)
brew install node

# Install Claude Code globally
npm install -g @anthropic-ai/claude-code

# Verify
claude --version
```

If you do not use Homebrew, download the Node.js installer from
[nodejs.org](https://nodejs.org/).

##### Windows

1. Download and install Node.js 22 LTS from [nodejs.org](https://nodejs.org/).
   Check **Add to PATH** during installation.

2. Open a new terminal (PowerShell, Command Prompt, or Git Bash) and install
   Claude Code:

```powershell
npm install -g @anthropic-ai/claude-code
```

3. Verify:

```powershell
claude --version
```

**Recommended:** Use Git Bash or WSL for the best Claude Code experience on
Windows. If using WSL, follow the Ubuntu instructions above instead.

##### First launch

After installation, navigate to the repository root and start Claude Code:

```bash
cd ~/repo/requirements
claude
```

On first launch, Claude Code will prompt you to log in to your Anthropic
account or configure an API key. Follow the on-screen instructions.

Once authenticated, Claude Code reads `CLAUDE.md` and is ready to use. You
only need to authenticate once — the session persists across restarts.

##### Keeping Claude Code up to date

```bash
npm update -g @anthropic-ai/claude-code
```

##### Setting up Python (required for validation)

The validation scripts require Python. If you have not set up Python yet,
follow [PYTHON-SETUP.md](./PYTHON-SETUP.md) before using `/validate-requirement`.

#### Slash commands (skills)

Claude Code has three slash commands that automate the most common requirement
tasks. Each command reads all relevant context (template, style guide, glossary,
category README, existing requirements, and research files) automatically.

| Command | Purpose |
|---------|---------|
| `/research-category` | Analyze a category for gaps and get suggested requirements with ready-to-use write commands |
| `/write-requirement` | Draft and write a complete requirement file |
| `/validate-requirement` | Run the quality gate and validation script on a requirement |

#### Step-by-step: Drafting your first requirement

1. Open a terminal in the repository root and start Claude Code:

```bash
cd ~/repo/requirements
claude
```

2. Research your category to see what has been written and what gaps remain:

```text
/research-category training 09-rdma-transport
```

Claude Code will read the category README, existing requirements, and all
linked research files, then present a numbered list of suggested requirements.
Each suggestion includes a ready-to-use `/write-requirement` command you can
copy-paste.

3. Write a requirement using the suggested command (or compose your own):

```text
/write-requirement training 09-rdma-transport REQ-TRN-RDMA-002 "Maximum RDMA latency within a pod for distributed training"
```

Claude Code will read all context, draft the requirement following the template
and style guide, check for duplicate REQ-IDs, and write the file directly.

4. Validate the requirement:

```text
/validate-requirement teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
```

5. Review the output and ask for adjustments if needed. When satisfied, commit:

```text
commit and push
```

Or do it yourself:

```bash
git add teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
git commit -m "Add RDMA pod latency requirement for training"
git push
```

#### Slash command reference

**Research a category (find gaps and get suggestions):**

```text
/research-category <team> <category-directory>
```

Examples:

```text
/research-category training 08-congestion-management
/research-category inferencing 12-monitoring-telemetry
```

**Write a requirement (draft, write, and save):**

```text
/write-requirement <team> <category-directory> <REQ-ID> "<topic description>"
```

Examples:

```text
/write-requirement training 09-rdma-transport REQ-TRN-RDMA-002 "Maximum RDMA latency within a pod"
/write-requirement inferencing 07-quality-of-service REQ-INF-QOS-003 "DSCP marking preservation across VXLAN encapsulation"
```

**Validate a requirement (quality gate + script):**

```text
/validate-requirement <path-to-requirement-file>
```

Examples:

```text
/validate-requirement teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md
/validate-requirement teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md
```

#### Example workflow: writing three requirements in one session

Here is a realistic session where a student writes multiple requirements in
one sitting using the slash commands together:

```text
> /research-category training 09-rdma-transport

  Claude analyzes the category, reads existing requirements and research,
  then suggests 5 new requirements with ready-to-use /write-requirement
  commands.

> /write-requirement training 09-rdma-transport REQ-TRN-RDMA-002 "Maximum RDMA latency within a pod"

  Claude reads all context, drafts the requirement, writes the file,
  and shows a summary. You review it and ask for changes if needed.

> The latency threshold seems too tight — change it from 5 to 10 microseconds

  Claude edits the file and confirms the change.

> /validate-requirement teams/training/09-rdma-transport/REQ-TRN-RDMA-002.md

  Claude runs the validation script and quality gate. If anything fails,
  it fixes the issue automatically and re-validates.

> /write-requirement training 09-rdma-transport REQ-TRN-RDMA-003 "RoCEv2 transport mode"

  Claude writes the next requirement. The flow continues.

> /validate-requirement teams/training/09-rdma-transport/REQ-TRN-RDMA-003.md
> commit and push
```

Each cycle (write, review, validate, commit) takes roughly 5 minutes.

#### Free-form prompts still work

You can also use natural-language prompts for tasks the slash commands do not
cover.

**Review an existing requirement:**

```text
Read teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md and review
it using the quality gate prompt in standards/quality-gate-prompt.md.
Tell me what needs to change.
```

**Cross-check a category for consistency:**

```text
Read all requirement files in teams/training/09-rdma-transport/ and check
for contradictions, duplicate topics, inconsistent thresholds, and gaps.
Compare against the category README for missing topics.
```

**Normalize writing style:**

```text
Read standards/writing-style-guide.md and standards/glossary.md, then
review REQ-TRN-RDMA-001.md for terminology inconsistencies. Rewrite
any non-standard terms to match the glossary.
```

**Research a topic before writing:**

```text
Read research/blueprints/nvidia/README.md and research/blueprints/arista/README.md.
Summarize what both vendors say about adaptive routing for AI workloads.
I need this background to write a load-balancing requirement.
```

#### How Claude Code skills work

The slash commands above are powered by **skill files** — markdown files stored
in `.claude/commands/` at the repository root. When you type a slash command,
Claude Code reads the corresponding skill file and follows its instructions.

The three project skills are:

| File | Command |
|------|---------|
| `.claude/commands/research-category.md` | `/research-category` |
| `.claude/commands/write-requirement.md` | `/write-requirement` |
| `.claude/commands/validate-requirement.md` | `/validate-requirement` |

Each skill file has the same structure:

1. **Title and description** — what the skill does
2. **Arguments** — what the user passes (`$ARGUMENTS` is replaced with whatever
   you type after the command name)
3. **Instructions** — step-by-step directions Claude follows

Because skills are just markdown files checked into the repo, any student can
read, improve, or add new skills by editing files in `.claude/commands/`.

#### Creating a new skill

To add a new slash command to the project:

1. Create a new markdown file in `.claude/commands/`. The filename becomes the
   command name (e.g., `cross-check.md` becomes `/cross-check`).

2. Follow this structure:

```markdown
# Skill Title

One-sentence description of what this skill does.

## Arguments

- **input**: $ARGUMENTS (format description and example)

## Instructions

Step-by-step instructions for Claude to follow. Be specific:

### Step 1: Read context

Tell Claude which files to read and why.

### Step 2: Do the work

Describe the analysis, drafting, or validation logic.

### Step 3: Present results

Describe the output format the user should see.
```

3. Commit the file to `main`. The skill is immediately available to all
   students using Claude Code in this repo.

#### Example: a cross-check skill

Here is an example skill that cross-checks all requirements within a category
for contradictions and gaps. Save this as `.claude/commands/cross-check.md`:

```markdown
# Cross-Check a Category

Compare all requirements in a category for contradictions, duplicate
topics, inconsistent thresholds, and missing dependencies.

## Arguments

- **input**: $ARGUMENTS (format: `<team> <category-directory>`,
  e.g., `training 09-rdma-transport`)

## Instructions

### Step 1: Read context

Read `standards/glossary.md` and `teams/<team>/<category>/README.md`.

### Step 2: Read all requirements

Glob for `REQ-*.md` in `teams/<team>/<category>/` and read each one.

### Step 3: Analyze

For each pair of requirements, check for:
- Contradictory thresholds (e.g., one requires X > 100 and another
  requires X < 50)
- Overlapping scope (two requirements that test the same thing)
- Missing cross-dependencies (requirement A assumes something that
  requirement B defines, but A does not list B as a dependency)
- Terminology inconsistencies (different terms for the same concept)

### Step 4: Compare against README

Check the category README's "Suggested Requirement Topics" for topics
that have no matching requirement yet.

### Step 5: Report

Present findings as:
- **Conflicts**: contradictions or overlaps with specific REQ-IDs
- **Missing dependencies**: which REQ-IDs should reference each other
- **Gaps**: topics from the README that are not yet covered
- **Terminology**: any terms that do not match the glossary
```

#### Ideas for new skills

Here are skills that would be useful for this project. Any student can create
them:

| Skill name | What it would do |
|------------|-----------------|
| `cross-check` | Compare all requirements in a category for contradictions and gaps (example above) |
| `progress-report` | Run the progress script and summarize how many requirements each student has completed |
| `normalize-style` | Read all requirements in a category and fix glossary term inconsistencies |
| `compare-teams` | Compare training vs. inferencing requirements in the same category to find divergence |
| `build-package` | Run the full build, report errors, and fix what it can |

#### Improving an existing skill

The three project skills are in `.claude/commands/`. If a skill produces results
you want to adjust — for example, if `/research-category` should suggest more
requirements or include additional research sources — edit the skill file
directly:

1. Read the current skill:
   ```bash
   cat .claude/commands/research-category.md
   ```

2. Edit the instructions in your text editor or ask Claude Code:
   ```text
   Read .claude/commands/research-category.md and update it to also
   read the vendor blueprint files under research/blueprints/ when
   researching a category.
   ```

3. Commit and push. The updated behavior applies immediately for all students.

---

### Option C: Codex or Other CLI Agents

If you are using OpenAI Codex, Cursor, or another CLI-based agent:

1. Point the agent to [`AGENTS.md`](../AGENTS.md) — it defines four roles:
   - `requirement-author` for drafting
   - `requirement-reviewer` for quality checks
   - `requirement-integrator` for package builds
   - `research-assistant` for technical background

2. Use the same prompt patterns as Claude Code, but reference the agent role:

```text
Acting as the requirement-author role defined in AGENTS.md, draft
REQ-TRN-RDMA-002 about maximum RDMA latency within a pod. Read the
category README, template, and style guide first.
```

---

## Stage 1: Draft

Goal: produce a first draft that already fits the template.

Use:

- [`standards/llm-prompts.md`](../standards/llm-prompts.md) (Stage 1 prompt)
- [`standards/requirement-template.md`](../standards/requirement-template.md)
- the relevant research summary or topic brief

Ask the model to:

- stay vendor-neutral in the requirement statement
- use RFC 2119 language
- produce one atomic requirement
- include measurable thresholds with units
- state its assumptions

## Stage 2: Review

Goal: find weakness before you start polishing.

Use:

- [`standards/quality-gate-prompt.md`](../standards/quality-gate-prompt.md)
- the review prompts in [`standards/llm-prompts.md`](../standards/llm-prompts.md) (Stage 2)

Have the model score the requirement against:

- structure
- atomicity
- measurability
- vendor neutrality
- terminology consistency
- standards/reference quality

## Stage 3: Refine

Goal: fix every real issue identified in review.

Typical refinement work:

- replace vague adjectives with thresholds
- tighten rationale around workload impact
- split combined requirements into multiple files
- align terms with the glossary
- add dependencies and standards references

## Stage 4: Validate

Goal: catch structural and consistency issues automatically.

**Per-file validation** (run before every commit):

```bash
python3 scripts/validate-requirement.py <file>
```

**Package-level validation** (run before pushing or at milestones):

```bash
python3 scripts/build-package.py --validate-only
```

Do not skip this stage even if the LLM says the requirement is perfect. See
[`scripts/README.md`](../scripts/README.md) for full script documentation and
the complete publishing workflow.

## Stage 5: Cross-Check

Goal: make sure your requirement fits the package around it.

Do this when:

- your category has 3 or more requirements
- you are introducing a new threshold that other categories may depend on
- you are touching shared infrastructure topics
- your team is preparing for a milestone review

Cross-check for:

- duplicate requirements
- contradictory thresholds
- mismatched terminology
- missing dependencies
- inferencing/training divergence that should be explicit

## Stage 6: Commit

Goal: push clean work to `main`.

```bash
git pull
git add <file>
git commit -m "Describe the change"
git push
```

---

## Practical Rules for Students

- Never ask an LLM to "just write the whole category"
- Never accept a cited standard without checking it is real
- Never let a model invent a dependency ID
- Never paste vendor product names into the requirement statement
- Always keep your own engineering judgment in the loop

## Peer Review Workflow

Use this before major milestones:

1. Swap one category with a teammate
2. Run the quality gate prompt on each other's requirements
3. Mark issues as PASS, WARN, or FAIL
4. Fix FAIL items before new drafting starts

This catches consistency problems earlier than end-of-semester review.

## Best Tool for Each Task

| Task | Best Tool |
|------|-----------|
| find gaps and decide what to write next | Claude Code `/research-category` |
| draft a new requirement end-to-end | Claude Code `/write-requirement` |
| validate before committing | Claude Code `/validate-requirement` |
| quick draft from a prompt (no CLI) | ChatGPT / Claude.ai / Gemini |
| package-wide conflict checking | local scripts plus LLM review |
| terminology normalization | `Normalize Writing Style` prompt |
| pre-check-in review | [`standards/quality-gate-prompt.md`](../standards/quality-gate-prompt.md) |

## Realistic Cadence

**With Claude Code slash commands**, one solid requirement will take:

- 2-5 minutes to run `/research-category` and pick a topic
- 2-5 minutes to run `/write-requirement` and review the draft
- 2-5 minutes to run `/validate-requirement`, adjust, and commit

**With a web-based LLM**, one solid requirement will take:

- 10-20 minutes of research review and context pasting
- 10-15 minutes of drafting
- 5-10 minutes of LLM review/refinement
- 2-5 minutes of script validation and commit cleanup

Either way, the project should move in small, frequent commits rather than large
dump uploads.

## Quick Reference: Which Files to Read

| When you need to... | Read this file |
|---------------------|---------------|
| See the drafting prompt | [`standards/llm-prompts.md`](../standards/llm-prompts.md) (Stage 1) |
| See the review prompt | [`standards/llm-prompts.md`](../standards/llm-prompts.md) (Stage 2) |
| See the full quality gate | [`standards/quality-gate-prompt.md`](../standards/quality-gate-prompt.md) |
| Look up correct terminology | [`standards/glossary.md`](../standards/glossary.md) |
| Check the template structure | [`standards/requirement-template.md`](../standards/requirement-template.md) |
| Understand your category scope | `teams/<team>/<category>/README.md` |
| Research vendor approaches | `research/blueprints/<vendor>/README.md` |
| Research a technical topic | `research/topics/<topic>.md` |

## Quick Reference: Claude Code Slash Commands

| Command | What it does |
|---------|--------------|
| `/research-category training 08-congestion-management` | Analyze category, show gaps, suggest requirements |
| `/write-requirement training 08-congestion-management REQ-TRN-CG-002 "PFC watchdog timer"` | Draft and write a requirement file |
| `/validate-requirement teams/training/08-congestion-management/REQ-TRN-CG-002.md` | Run quality gate and validation |
