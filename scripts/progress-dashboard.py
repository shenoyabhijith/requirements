#!/usr/bin/env python3
"""
Simple progress dashboard for requirement coverage by team and category.
"""

from __future__ import annotations

import importlib.util
import sys
from collections import Counter
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent

spec = importlib.util.spec_from_file_location("build_package", SCRIPT_DIR / "build-package.py")
build = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = build
spec.loader.exec_module(build)


def main() -> None:
    requirements = build.collect_requirements()
    records = [build.load_requirement_record(path) for path, _team in requirements]
    records = [record for record in records if record is not None]

    print("AI Datacenter Network Requirements Progress")
    print("=" * 44)
    print()
    print(f"Total requirement files: {len(records)}")
    print()

    for team_dir in build.TEAM_TO_CODE:
        team_records = [record for record in records if record.team_dir == team_dir]
        status_counts = Counter(record.status or "Unknown" for record in team_records)
        print(f"{build.TEAM_TO_DISPLAY[team_dir]} Team")
        print("-" * (len(build.TEAM_TO_DISPLAY[team_dir]) + 5))
        print(
            f"Requirements: {len(team_records)} | "
            f"Draft: {status_counts.get('Draft', 0)} | "
            f"Review: {status_counts.get('Review', 0)} | "
            f"Final: {status_counts.get('Final', 0)}"
        )
        print()
        print(f"{'Category':35} {'Count':>5} {'Draft':>5} {'Review':>6} {'Final':>5}")
        for category_dir, _code, domain in build.CATEGORY_INFO:
            category_records = [record for record in team_records if record.category_dir == category_dir]
            category_status = Counter(record.status or "Unknown" for record in category_records)
            print(
                f"{domain[:35]:35} "
                f"{len(category_records):>5} "
                f"{category_status.get('Draft', 0):>5} "
                f"{category_status.get('Review', 0):>6} "
                f"{category_status.get('Final', 0):>5}"
            )
        print()


if __name__ == "__main__":
    main()
