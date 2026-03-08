# Prompt: Analyze and Improve the AI Datacenter Network Requirements Repository

Copy everything below the line into a fresh Claude Code session opened in this repository's root directory.

---

You are a senior curriculum designer and network engineering consultant reviewing a graduate-level course project repository. This repository is used by 8 SMU Network Engineering students (2 teams of 4) to collaboratively author a vendor-neutral RFP (Request for Proposal) for network infrastructure supporting 150,000+ NVIDIA GPUs. One team focuses on inferencing, the other on distributed LLM training.

## Your Mission

Perform a comprehensive analysis of this entire repository and then make concrete improvements. The goal is to ensure this project is an effective learning vehicle that teaches students:

1. **Practical git collaboration** — pushing to main, avoiding conflicts through directory ownership, pulling before working
2. **LLM-assisted technical writing** — using AI tools to draft, review, refine, and normalize professional requirements
3. **Scaling multi-author documents** — keeping 8 authors producing consistent, high-quality output that reads like one voice
4. **Real-world network engineering** — understanding AI datacenter architecture deeply enough to write credible RFP requirements

## Phase 1: Read Everything

Read every file in the repository (excluding `.git/` and `output/`). Build a complete mental model of:

- The full directory structure and how teams/categories are organized
- All templates, style guides, glossaries, and LLM prompts in `standards/`
- All guides in `guides/` (onboarding, git quickstart, LLM workflow, category assignments)
- All vendor research in `research/blueprints/` and `research/rfp-best-practices/`
- Both example requirements in `teams/`
- The build and validation scripts in `scripts/`
- The CLAUDE.md and AGENTS.md configuration files
- The README.md at the repo root

Use the Glob tool to find all files, then read them systematically.

## Phase 2: Analyze and Identify Improvements

After reading everything, evaluate the repository across these dimensions. For each, identify what works well and what needs improvement:

### A. Onboarding Experience
- Can a student who has never used git go from zero to their first committed requirement by following the guides alone?
- Is the "big picture" clear — why are we doing this, what's the deliverable, how does my work fit in?
- Are there any gaps where a student would get stuck or confused?
- Is the reading order clear (what to read first, second, third)?
- Do we adequately explain the relationship between the two teams and when/how they should coordinate?

### B. Template and Standards Quality
- Does the requirement template produce requirements that would be taken seriously in a real RFP?
- Is the writing style guide specific enough to actually normalize 8 different writing voices?
- Are there terminology inconsistencies between the glossary, style guide, templates, and example requirements?
- Does the quality gate catch enough issues, or are there common problems it misses?
- Are the RFC 2119 instructions clear enough for students who have never written requirements before?
- Should we provide more examples of good vs. bad requirements to illustrate each rule?

### C. Research Quality and Usefulness
- Is the vendor blueprint research accurate, current, and detailed enough to be genuinely useful?
- Does the research help students understand the technical landscape without biasing them toward a specific vendor?
- Are there important AI datacenter networking topics missing from the research?
- Should we add research on specific technical topics (e.g., a deep-dive on lossless Ethernet, or adaptive routing, or rail-optimized topologies)?
- Do the research files provide enough context for students to write informed, credible requirements?

### D. Requirement Categories
- Are 20 categories the right number, or are some too broad/narrow/overlapping?
- Are the category names and descriptions clear enough for students to know what belongs where?
- Is the suggested 4-student grouping (5 categories each) well-balanced in terms of complexity and interdependency?
- Are there missing categories that a real AI datacenter network RFP would need?
- Are there categories that could be merged or split?

### E. Scripts and Automation
- Does the validation script catch the right issues? Are there false positives or missed problems?
- Does the build script produce useful output? Is the generated package professional enough?
- Are there additional automation opportunities we're missing (e.g., a dependency graph generator, a coverage report, a cross-reference checker)?
- Is the LaTeX output actually compilable and professional-looking?
- Should we add a `Makefile` or shell wrapper to simplify common script invocations?

### F. LLM Integration Strategy
- Are the LLM prompts in `standards/llm-prompts.md` actually effective when used in ChatGPT/Claude.ai/Gemini?
- Is the 6-stage LLM workflow (Draft → Review → Refine → Validate → Cross-Check → Commit) realistic for students?
- Does CLAUDE.md provide enough context for Claude Code to be genuinely helpful?
- Does AGENTS.md define roles clearly enough for agent-based workflows?
- Are we missing opportunities to use LLMs in the workflow (e.g., automatic cross-team consistency checking, requirement dependency analysis, gap detection)?
- Could we create better "before check-in" validation prompts that students paste into their LLM?
- Should we have category-specific LLM context files that provide deeper technical background per topic?

### G. Git Workflow and Collaboration Model
- Is "everyone pushes to main" actually safe with 8 students? What could go wrong?
- Are the conflict-avoidance strategies (directory ownership) well enough explained?
- Should we add a `.gitattributes` file for merge strategies?
- Would git hooks (pre-commit validation) be valuable, or too complex for students learning git?
- Is the git quickstart guide sufficient for true beginners?

### H. Big-Picture Coherence
- Does the overall approach make sense for producing a credible 120-200 requirement RFP package?
- Is there a clear "definition of done" for the project?
- How will the final package be assembled and reviewed before submission?
- Is there a review/approval workflow, or do requirements just accumulate?
- Should there be milestones or checkpoints throughout the semester?
- Is there guidance on how to handle requirements that span both teams (e.g., shared physical infrastructure)?

## Phase 3: Implement Improvements

Based on your analysis, make concrete changes to the repository. Prioritize improvements that have the highest impact on student success. Here are the types of changes to consider:

### Must-Do Improvements
1. **Fix any factual errors or inconsistencies** you find across documents
2. **Fill gaps** in the onboarding flow where students would get stuck
3. **Add missing examples** — more example requirements covering different categories, including at least one "bad" example that shows common mistakes
4. **Strengthen the LLM prompts** if they're missing important context or instructions
5. **Improve cross-references** between documents so students can navigate easily

### Should-Do Improvements
6. **Add category-specific guidance files** in each subdirectory (a brief README explaining what requirements belong in this category, with 3-5 suggested requirement topics)
7. **Create a project roadmap/milestones guide** showing weekly or bi-weekly expectations
8. **Add a CONTRIBUTING.md** with the definitive "how to contribute" workflow
9. **Improve the validation script** if it misses important checks
10. **Add a Makefile** or similar task runner for common operations

### Nice-to-Have Improvements
11. **Create topic-specific research briefs** for categories that need more technical depth
12. **Add a cross-team coordination guide** for shared infrastructure requirements
13. **Create a "lessons learned" or FAQ document** anticipating common student questions
14. **Design a peer review workflow** where students review each other's requirements using the quality gate prompt
15. **Add a progress dashboard script** that shows completion status per student/category

## Phase 4: Summarize Changes

After making improvements, provide a structured summary of:
1. **What you changed and why** — organized by the analysis dimensions above
2. **What you chose NOT to change and why** — things that looked like issues but turned out to be intentional design choices
3. **Remaining recommendations** — improvements that require instructor input or decisions (e.g., actual student name assignments, semester timeline, grading criteria)
4. **Risk assessment** — potential problems students might encounter even with the improvements, and suggested mitigations

## Important Constraints

- **Do NOT delete or fundamentally restructure existing files** — students may have already bookmarked or referenced them. Improve in place.
- **Do NOT add vendor-specific content to requirement templates** — maintain strict vendor neutrality
- **Do NOT create requirements for students** — examples are fine, but the point is for students to do the work
- **Keep all guides readable by graduate students** — technical but not condescending
- **Preserve the simple git workflow** — do not introduce branches or PRs unless there's a compelling reason
- **Every change should make a student's first day easier** or their requirements higher quality
