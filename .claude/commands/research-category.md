# Research a Requirements Category

Research a specific requirements category and suggest new requirements to write.

## Arguments

- **team**: $ARGUMENTS (format: `<team> <category-directory>`, e.g., `training 08-congestion-management` or `inferencing 12-monitoring-telemetry`)

## Instructions

You are researching a requirements category to find gaps and suggest new requirements.

### Step 1: Parse the arguments

Extract the team name and category directory from the arguments. The team must be either `training` or `inferencing`. The category directory is the subdirectory name (e.g., `08-congestion-management`).

### Step 2: Read all context files

Read these files in parallel:

1. `teams/<team>/<category>/README.md` — the category guide with suggested topics
2. `standards/requirement-template.md` — the required format
3. `standards/writing-style-guide.md` — terminology and conventions
4. `standards/glossary.md` — preferred terms

### Step 3: Read existing requirements

Use Glob to find all `REQ-*.md` files in `teams/<team>/<category>/`. Read each one to understand what has already been written.

### Step 4: Read related research

The category README lists relevant research files under "Relevant Research". Read each linked research topic file from `research/topics/`.

### Step 5: Identify gaps

Compare the category README's "Suggested Requirement Topics" against the existing requirements. Identify topics that are not yet covered or could use additional requirements.

### Step 6: Suggest 3-5 new requirements

For each suggestion, provide:

- **Suggested REQ-ID**: Follow the naming pattern `REQ-{INF|TRN}-{CAT}-{NNN}` using the next available number
- **Title**: A concise title following the style guide
- **Core idea**: One sentence describing what the requirement would mandate
- **RFC 2119 keyword**: Which keyword (SHALL/SHOULD/MAY) is appropriate and why
- **Key threshold**: At least one measurable parameter with units
- **Rationale sketch**: Why this matters for the team's workload (inferencing or training)
- **Write command**: The exact `/write-requirement` slash command the user can copy-paste to draft this requirement, formatted as: `/write-requirement <team> <category-directory> <REQ-ID> "<short topic description>"`

### Output format

Present the suggestions as a numbered list. Each suggestion must end with a fenced code block containing the ready-to-use `/write-requirement` command. After presenting, ask the user which requirement they'd like to write, or if they want to adjust any suggestion before proceeding.
