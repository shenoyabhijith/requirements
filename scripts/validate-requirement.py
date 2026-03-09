#!/usr/bin/env python3
"""
Validate one or more requirement files.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

spec = importlib.util.spec_from_file_location("build_package", SCRIPT_DIR / "build-package.py")
build = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = build
spec.loader.exec_module(build)


def relative_to_repo(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/validate-requirement.py <file> [<file> ...]")
        print()
        print("Validates requirement files against the repository quality gates.")
        sys.exit(1)

    all_passed = True
    for raw_path in sys.argv[1:]:
        file_path = Path(raw_path)
        if not file_path.exists():
            print(f"FAIL  {raw_path}")
            print("      - ERROR: File not found")
            all_passed = False
            continue

        if file_path.suffix == ".md":
            result = build.validate_requirement_md(file_path)
        elif file_path.suffix == ".json":
            result = build.validate_requirement_json(file_path)
        else:
            print(f"SKIP  {raw_path}")
            print("      - Unsupported format")
            continue

        display_path = relative_to_repo(file_path.resolve())
        if result.passed and not result.warnings:
            print(f"PASS  {display_path}")
            continue

        if result.passed:
            print(f"WARN  {display_path}")
            for warning in result.warnings:
                print(f"      - WARN: {warning}")
            continue

        print(f"FAIL  {display_path}")
        for error in result.errors:
            print(f"      - ERROR: {error}")
        for warning in result.warnings:
            print(f"      - WARN: {warning}")
        all_passed = False

    print()
    if all_passed:
        print("All files passed validation.")
    else:
        print("Some files failed validation. Fix errors before committing.")
        sys.exit(1)


if __name__ == "__main__":
    main()
