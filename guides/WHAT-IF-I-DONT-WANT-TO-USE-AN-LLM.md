# What If I Don't Want to Use an LLM?

Using Claude Code or any other AI tool is **not required** for this project. The
slash commands and LLM workflows exist to speed things up, but the requirements
themselves are what matter. You can produce high-quality work entirely by hand.

This guide covers the manual workflow and how to submit your work through the
GitHub web interface if you prefer not to use the command line at all.

## What Is Still Required

Whether or not you use an LLM, every requirement you submit must meet the same
standards:

- **Follow the template exactly** — copy `standards/requirement-template.md` and
  fill in every section. See [REQUIREMENT-EXAMPLES.md](./REQUIREMENT-EXAMPLES.md)
  for completed examples.
- **Use RFC 2119 language** — exactly one SHALL, SHOULD, or MAY per requirement
  statement. See `standards/writing-style-guide.md`.
- **Stay vendor-neutral** — no product names in the requirement statement. Describe
  capabilities, not brands.
- **Include measurable thresholds** — numbers, units, and conditions. Not "high
  performance" but "minimum 400 Gbps per GPU NIC."
- **Use glossary terminology** — see `standards/glossary.md` for preferred terms
  (e.g., "GPU compute node" not "server").
- **Write a real rationale** — 2-3 sentences connecting the requirement to
  inferencing or training workload outcomes.
- **No placeholder text** — every bracketed `[example]` in the template must be
  replaced with real content.

## The Manual Workflow

### Step 1: Research Your Category

Read these files before writing:

1. Your category README — `teams/<team>/<NN-category>/README.md`
2. The suggested topics listed in that README
3. The linked research files under `research/topics/`
4. Existing requirements in your category directory (to avoid duplicates)

### Step 2: Copy the Template

Copy `standards/requirement-template.md` to a new file in your category directory.
Name it following the pattern:

```
REQ-{INF|TRN}-{CAT}-{NNN}.md
```

For example: `REQ-TRN-CG-003.md`

Check existing files in the directory to find the next available number.

### Step 3: Fill In the Requirement

Open the copied file in any text editor and replace every section with real content.
Use the writing style guide and glossary for terminology. Refer to
[REQUIREMENT-EXAMPLES.md](./REQUIREMENT-EXAMPLES.md) if you are unsure what a
completed requirement looks like.

### Step 4: Self-Review

Before submitting, check your work against the quality gate:

- [ ] Uses exactly one SHALL, SHOULD, or MAY
- [ ] No vendor product names in the requirement statement
- [ ] Has measurable thresholds with units
- [ ] Rationale ties to inferencing or training outcomes
- [ ] All template sections are filled in
- [ ] No placeholder text remains
- [ ] REQ-ID in the heading matches the filename
- [ ] Uses glossary terms consistently
- [ ] Dependencies list real REQ-IDs or `None`
- [ ] References cite real standards (IEEE, IETF, OCP, etc.)

### Step 5: Submit Your File

You have two options: the Git command line or the GitHub web interface.

## Option A: Git Command Line

If you have Git and Python set up, this is the standard path:

```bash
git pull
python3 scripts/validate-requirement.py <your-file>
python3 scripts/build-package.py --validate-only
git add <your-file>
git commit -m "Add <brief description>"
git push
```

See [GIT-QUICKSTART.md](./GIT-QUICKSTART.md) for full instructions.

## Option B: GitHub Web Interface (No Git Required)

If you do not want to install Git or use the command line, you can upload your
requirement file directly through the GitHub website.

### Uploading a File

1. Open the repository on GitHub in your browser.
2. Navigate to your category directory (e.g., `teams/training/08-congestion-management/`).
3. Click the **"Add file"** dropdown button near the top of the file list.
4. Select **"Upload files"**.
5. Drag and drop your `.md` file into the browser window, or click **"choose your
   files"** to select it from your computer.
6. In the **"Commit changes"** section at the bottom:
   - Write a short commit message (e.g., "Add PFC watchdog timer requirement").
   - Make sure **"Commit directly to the `main` branch"** is selected.
7. Click **"Commit changes"**.

Your file is now in the repository. Other students and the instructor can see it
immediately.

### Creating a File Directly in the Browser

You can also write your requirement directly in the GitHub editor without creating
a local file first:

1. Navigate to your category directory on GitHub.
2. Click **"Add file"** and select **"Create new file"**.
3. Type the filename in the name field at the top (e.g., `REQ-TRN-CG-003.md`).
4. Paste or type your requirement content in the editor.
5. Click **"Preview"** to see the rendered Markdown and check formatting.
6. Click **"Commit changes..."**, enter a commit message, and click **"Commit changes"**.

### Using the github.dev Editor

For a more comfortable editing experience, press the `.` (period) key on any
repository page to open the **github.dev** web editor. This gives you a VS Code-like
interface in your browser with a file tree, syntax highlighting, and Markdown
preview — no installation required.

### Limitations of the Web Interface

- You **cannot run the validation scripts** from the browser. Your file will not be
  checked until someone runs `python3 scripts/build-package.py --validate-only`
  locally. If your file has errors, you may be asked to fix them.
- File uploads are limited to **25 MB per file** and **100 files at a time** (not a
  concern for Markdown requirement files).
- You should **refresh the page** before uploading to make sure you are looking at
  the latest version of the repository.

### GitHub Documentation

- [Adding a file to a repository](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
- [Creating new files](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files)
- [The github.dev web-based editor](https://docs.github.com/en/codespaces/the-githubdev-web-based-editor)

## What You Lose Without an LLM

Being transparent about the tradeoffs:

| Task | With Claude Code | Without an LLM |
|------|-----------------|----------------|
| Researching gaps in a category | `/research-category` reads all context automatically (~2 min) | Read the README, research files, and existing requirements yourself (~15 min) |
| Drafting a requirement | `/write-requirement` produces a template-compliant draft (~3 min) | Copy the template and fill it in manually (~20 min) |
| Validating before commit | `/validate-requirement` runs scripts and quality gate (~2 min) | Run the script manually and self-review against the checklist (~10 min) |
| Fixing terminology | Claude Code applies glossary terms automatically | Find and replace terms yourself |

The output quality can be identical either way. The difference is speed. A student
using Claude Code can produce 3-6 validated requirements per hour. A student working
manually might produce 1-2 per hour. Both are acceptable.

## Summary

1. Read the template, style guide, and glossary
2. Research your category using the README and linked research files
3. Copy the template and fill it in completely
4. Self-review against the quality gate checklist above
5. Submit via `git push` or the GitHub web upload
6. Fix any validation errors if the instructor or a teammate flags them
