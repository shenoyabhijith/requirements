# Validate a Requirement

Validate a requirement file against all quality gates, fix any issues, and re-validate.

## Arguments

- **file**: $ARGUMENTS (the path to the requirement file, e.g., `teams/training/08-congestion-management/REQ-TRN-CG-001.md`)

## Instructions

You are performing a full quality validation on a requirement file.

### Step 1: Verify the file exists

Read the file at the given path. If it doesn't exist, tell the user and stop.

### Step 2: Run the validation script

Run:
```bash
python3 scripts/validate-requirement.py <file>
```

Record all PASS, WARN, and FAIL results.

### Step 3: Run the quality gate review

Read `standards/quality-gate-prompt.md` and evaluate the requirement against every criterion:

1. **Template structure**: All sections present and properly formatted
2. **RFC 2119 language**: SHALL/SHOULD/MAY used correctly in the statement
3. **Vendor neutrality**: No vendor product names in the requirement statement (NVIDIA GPU references are acceptable as workload context)
4. **Atomicity**: One requirement per statement, one main idea
5. **Measurability**: Thresholds include numbers, units, and conditions
6. **Testability**: Compliance criteria describe observable, repeatable evidence
7. **Rationale quality**: Connects to workload outcomes, not generic "performance"
8. **Terminology**: Uses glossary terms from `standards/glossary.md`
9. **REQ-ID consistency**: Filename, REQ-ID in heading, team, and category all match
10. **No placeholder text**: No bracketed template placeholders remain
11. **Dependencies**: Real REQ-IDs or `None`
12. **References**: Real standards/specifications, not invented

### Step 4: Report results

Present results as a checklist:
- PASS items with a checkmark
- WARN items with a warning note
- FAIL items with a clear description of what's wrong

### Step 5: Fix FAIL items

If any FAIL items were found:
1. Fix each issue in the file using the Edit tool
2. Re-run the validation script to confirm the fix
3. Show the user what changed

### Step 6: Fix WARN items (if requested)

Ask the user if they'd like WARN items addressed. If yes, fix them and re-validate.

### Step 7: Final validation

Run both validators one final time:
```bash
python3 scripts/validate-requirement.py <file>
python3 scripts/build-package.py --validate-only
```

Report the final status. If all checks pass, tell the user the file is ready to commit.
