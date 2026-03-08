#!/usr/bin/env python3
"""
Pre-check-in validator for individual requirement files.

Usage:
  python3 scripts/validate-requirement.py path/to/REQ-INF-TOPO-001.md
  python3 scripts/validate-requirement.py teams/inferencing/01-network-topology/*.md

Students should run this before every git add/commit to catch issues early.
"""

import sys
from pathlib import Path

# Reuse validation logic from the build script
sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module

# Import from build-package (handle the hyphen in the module name)
import importlib.util
spec = importlib.util.spec_from_file_location("build_package", Path(__file__).resolve().parent / "build-package.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/validate-requirement.py <file> [<file> ...]")
        print()
        print("Validates requirement files against the project quality gates.")
        print("Run this before committing to catch issues early.")
        sys.exit(1)

    files = [Path(f) for f in sys.argv[1:]]
    all_passed = True

    for file_path in files:
        if not file_path.exists():
            print(f"ERROR: File not found: {file_path}")
            all_passed = False
            continue

        if file_path.suffix == ".md":
            result = build.validate_requirement_md(file_path)
        elif file_path.suffix == ".json":
            result = build.validate_requirement_json(file_path)
        else:
            print(f"SKIP: Unsupported format: {file_path}")
            continue

        rel = file_path.name
        if result.passed and not result.warnings:
            print(f"  PASS  {rel}")
        elif result.passed:
            print(f"  WARN  {rel}")
            for w in result.warnings:
                print(f"        - {w}")
        else:
            print(f"  FAIL  {rel}")
            for e in result.errors:
                print(f"        - ERROR: {e}")
            for w in result.warnings:
                print(f"        - WARN:  {w}")
            all_passed = False

    print()
    if all_passed:
        print("All files passed validation.")
    else:
        print("Some files failed validation. Fix errors before committing.")
        sys.exit(1)


if __name__ == "__main__":
    main()
