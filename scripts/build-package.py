#!/usr/bin/env python3
"""
Build Script: AI Datacenter Network Requirements Package
=========================================================

Scans the teams/ directory tree for requirement files (.md and .json),
validates them, and assembles a single consolidated requirements document.

Outputs:
  - output/requirements-package.md   (full Markdown document)
  - output/requirements-package.tex  (LaTeX version for PDF generation)
  - output/requirements-index.json   (machine-readable index of all requirements)
  - output/validation-report.md      (quality gate results)

Usage:
  python3 scripts/build-package.py [--validate-only] [--team inferencing|training] [--format md|tex|all]
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

# ─── Configuration ───────────────────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parent.parent
TEAMS_DIR = REPO_ROOT / "teams"
OUTPUT_DIR = REPO_ROOT / "output"
STANDARDS_DIR = REPO_ROOT / "standards"

TEAM_MAP = {
    "inferencing": "INF",
    "training": "TRN",
}

CATEGORY_DIRS = [
    "01-network-topology",
    "02-gpu-interconnect",
    "03-spine-leaf-architecture",
    "04-switching-fabric",
    "05-routing-protocols",
    "06-load-balancing",
    "07-quality-of-service",
    "08-congestion-management",
    "09-rdma-transport",
    "10-network-security",
    "11-out-of-band-management",
    "12-monitoring-telemetry",
    "13-cabling-optics",
    "14-power-cooling",
    "15-high-availability",
    "16-network-automation",
    "17-ip-addressing",
    "18-storage-networking",
    "19-external-connectivity",
    "20-performance-testing",
]

VENDOR_NAMES = [
    "cisco", "arista", "juniper", "nokia", "broadcom", "mellanox",
    "nexus", "catalyst", "meraki",
    "eos", "cloudvision",
    "junos", "apstra",
    "spectrum",  # NVIDIA Spectrum — allowed context-dependent
]

# Product model patterns (vendor-specific model numbers to flag)
VENDOR_PRODUCT_PATTERNS = [
    r"\b(nexus\s*\d{4})",
    r"\b(arista\s*\d{4})",
    r"\b(qfx\s*\d{4})",
    r"\b(ptx\s*\d{4})",
    r"\b(catalyst\s*\d{4})",
]

RFC2119_KEYWORDS = ["SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "MAY"]


# ─── Validation ──────────────────────────────────────────────────────────────

class ValidationResult:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.errors: list[str] = []
        self.warnings: list[str] = []

    @property
    def passed(self):
        return len(self.errors) == 0

    def error(self, msg: str):
        self.errors.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)


def validate_requirement_md(file_path: Path) -> ValidationResult:
    """Validate a Markdown requirement file against quality gates."""
    result = ValidationResult(file_path)
    content = file_path.read_text(encoding="utf-8")
    lines = content.strip().split("\n")

    # Check for REQ-ID in header
    if not re.search(r"REQ-(INF|TRN)-[A-Z]{2,4}-\d{3}", content):
        result.error("Missing or invalid REQ-ID (expected REQ-{INF|TRN}-{CAT}-{NNN})")

    # Check for required sections
    required_sections = [
        "Requirement Statement",
        "Rationale",
        "Category",
        "Compliance Criteria",
    ]
    for section in required_sections:
        if section.lower() not in content.lower():
            result.error(f"Missing required section: '{section}'")

    # Check for RFC 2119 keywords
    has_keyword = any(kw in content for kw in RFC2119_KEYWORDS)
    if not has_keyword:
        result.error("No RFC 2119 keywords (SHALL/SHOULD/MAY) found in requirement statement")

    # Check for vendor-specific language
    content_lower = content.lower()

    # Check statement section specifically for vendor names
    statement_match = re.search(
        r"## Requirement Statement\s*\n(.*?)(?=\n##|\Z)",
        content,
        re.DOTALL | re.IGNORECASE,
    )
    if statement_match:
        statement_text = statement_match.group(1).lower()
        for vendor in VENDOR_NAMES:
            if vendor in statement_text:
                result.error(f"Vendor-specific term '{vendor}' found in requirement statement")
        for pattern in VENDOR_PRODUCT_PATTERNS:
            if re.search(pattern, statement_text, re.IGNORECASE):
                result.error(f"Vendor product model found in requirement statement")

    # Check for measurable criteria
    has_numbers = bool(re.search(r"\d+\s*(Gbps|Tbps|Mpps|ms|us|µs|watts|W|dB|%|GB|TB)", content))
    if not has_numbers:
        result.warn("No quantitative thresholds detected — consider adding measurable criteria")

    # Check for metadata
    if "Author:" not in content and "author" not in content_lower:
        result.warn("Missing author metadata")
    if "Status:" not in content and "status" not in content_lower:
        result.warn("Missing status metadata")

    # Check minimum length
    if len(content) < 500:
        result.warn("Requirement appears too short — ensure all sections are filled out")

    return result


def validate_requirement_json(file_path: Path) -> ValidationResult:
    """Validate a JSON requirement file against the schema."""
    result = ValidationResult(file_path)

    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        result.error(f"Invalid JSON: {e}")
        return result

    # Check required fields
    required = ["requirement_id", "title", "statement", "rationale", "category", "metadata"]
    for field in required:
        if field not in data:
            result.error(f"Missing required field: '{field}'")

    # Check REQ-ID format
    req_id = data.get("requirement_id", "")
    if not re.match(r"^REQ-(INF|TRN)-[A-Z]{2,4}-\d{3}$", req_id):
        result.error(f"Invalid requirement_id format: '{req_id}'")

    # Check for RFC 2119 keywords in statement
    statement = data.get("statement", "")
    if not any(kw in statement for kw in RFC2119_KEYWORDS):
        result.error("No RFC 2119 keywords in statement")

    # Check for vendor names in statement
    statement_lower = statement.lower()
    for vendor in VENDOR_NAMES:
        if vendor in statement_lower:
            result.error(f"Vendor-specific term '{vendor}' found in statement")

    # Check metadata
    meta = data.get("metadata", {})
    if meta.get("status") not in ("Draft", "Review", "Final"):
        result.warn(f"Invalid or missing status: '{meta.get('status')}'")

    return result


# ─── Collection ──────────────────────────────────────────────────────────────

def collect_requirements(team_filter: str = None) -> list[tuple[Path, str]]:
    """Collect all requirement files from teams/ directory."""
    files = []
    for team_name in sorted(os.listdir(TEAMS_DIR)):
        team_path = TEAMS_DIR / team_name
        if not team_path.is_dir():
            continue
        if team_filter and team_name != team_filter:
            continue

        for cat_dir in sorted(os.listdir(team_path)):
            cat_path = team_path / cat_dir
            if not cat_path.is_dir():
                continue

            for req_file in sorted(os.listdir(cat_path)):
                req_path = cat_path / req_file
                if req_path.suffix in (".md", ".json") and req_file.startswith("REQ-"):
                    files.append((req_path, team_name))

    return files


# ─── Output Generation ──────────────────────────────────────────────────────

def generate_markdown_package(requirements: list[tuple[Path, str]], output_path: Path):
    """Generate a consolidated Markdown requirements document."""
    lines = []
    lines.append("# AI Datacenter Network Infrastructure Requirements Package")
    lines.append("")
    lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**Total Requirements:** {len(requirements)}")
    lines.append("**Scope:** Network infrastructure supporting 150,000+ NVIDIA GPUs")
    lines.append("")
    lines.append("**Prepared by:** SMU Network Engineering Special Topics — Spring 2026")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Table of contents
    lines.append("## Table of Contents")
    lines.append("")
    current_team = None
    current_cat = None
    for req_path, team in requirements:
        cat = req_path.parent.name
        if team != current_team:
            current_team = team
            lines.append(f"### {team.title()} Team")
            lines.append("")
            current_cat = None
        if cat != current_cat:
            current_cat = cat
            cat_label = cat.split("-", 1)[1].replace("-", " ").title() if "-" in cat else cat
            lines.append(f"#### {cat_label}")
            lines.append("")

        req_id = req_path.stem
        lines.append(f"- [{req_id}](#{req_id.lower()})")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Full requirements
    current_team = None
    current_cat = None
    for req_path, team in requirements:
        cat = req_path.parent.name

        if team != current_team:
            current_team = team
            lines.append(f"# {team.title()} Team Requirements")
            lines.append("")

        if cat != current_cat:
            current_cat = cat
            cat_label = cat.split("-", 1)[1].replace("-", " ").title() if "-" in cat else cat
            lines.append(f"## {cat_label}")
            lines.append("")

        content = req_path.read_text(encoding="utf-8")
        lines.append(content)
        lines.append("")
        lines.append("---")
        lines.append("")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Markdown package: {output_path}")


def generate_latex_package(requirements: list[tuple[Path, str]], output_path: Path):
    """Generate a LaTeX requirements document for PDF compilation."""
    lines = []
    lines.append(r"\documentclass[11pt,letterpaper]{article}")
    lines.append(r"\usepackage[margin=1in]{geometry}")
    lines.append(r"\usepackage{longtable}")
    lines.append(r"\usepackage{booktabs}")
    lines.append(r"\usepackage{hyperref}")
    lines.append(r"\usepackage{enumitem}")
    lines.append(r"\usepackage{fancyhdr}")
    lines.append(r"\usepackage{xcolor}")
    lines.append(r"\usepackage{titlesec}")
    lines.append("")
    lines.append(r"\pagestyle{fancy}")
    lines.append(r"\fancyhead[L]{AI Datacenter Network Requirements}")
    lines.append(r"\fancyhead[R]{SMU Network Engineering}")
    lines.append(r"\fancyfoot[C]{\thepage}")
    lines.append("")
    lines.append(r"\title{AI Datacenter Network Infrastructure\\Requirements Package}")
    lines.append(r"\author{SMU Network Engineering Special Topics --- Spring 2026}")
    lines.append(r"\date{\today}")
    lines.append("")
    lines.append(r"\begin{document}")
    lines.append(r"\maketitle")
    lines.append(r"\tableofcontents")
    lines.append(r"\newpage")
    lines.append("")

    current_team = None
    current_cat = None
    for req_path, team in requirements:
        cat = req_path.parent.name

        if team != current_team:
            current_team = team
            lines.append(f"\\section{{{team.title()} Team Requirements}}")
            lines.append("")

        if cat != current_cat:
            current_cat = cat
            cat_label = cat.split("-", 1)[1].replace("-", " ").title() if "-" in cat else cat
            lines.append(f"\\subsection{{{cat_label}}}")
            lines.append("")

        content = req_path.read_text(encoding="utf-8")
        # Convert markdown to basic LaTeX
        tex_content = md_to_latex(content)
        lines.append(tex_content)
        lines.append("")

    lines.append(r"\end{document}")
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  LaTeX package:    {output_path}")


def md_to_latex(md: str) -> str:
    """Basic Markdown to LaTeX conversion for requirement content."""
    result = md

    # Escape special LaTeX characters (except those used in our formatting)
    for char in ["&", "%", "$", "#", "_"]:
        result = result.replace(char, f"\\{char}")

    # Headers
    result = re.sub(r"^# (.+)$", r"\\subsubsection*{\1}", result, flags=re.MULTILINE)
    result = re.sub(r"^## (.+)$", r"\\paragraph{\1}", result, flags=re.MULTILINE)
    result = re.sub(r"^### (.+)$", r"\\subparagraph{\1}", result, flags=re.MULTILINE)

    # Bold
    result = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", result)

    # Italic
    result = re.sub(r"\*(.+?)\*", r"\\textit{\1}", result)

    # Bullet lists
    bullet_block = False
    new_lines = []
    for line in result.split("\n"):
        stripped = line.strip()
        if stripped.startswith("- "):
            if not bullet_block:
                new_lines.append("\\begin{itemize}")
                bullet_block = True
            new_lines.append(f"  \\item {stripped[2:]}")
        else:
            if bullet_block:
                new_lines.append("\\end{itemize}")
                bullet_block = False
            new_lines.append(line)
    if bullet_block:
        new_lines.append("\\end{itemize}")
    result = "\n".join(new_lines)

    return result


def generate_index(requirements: list[tuple[Path, str]], output_path: Path):
    """Generate a JSON index of all requirements."""
    index = {
        "generated": datetime.now().isoformat(),
        "total_requirements": len(requirements),
        "requirements": [],
    }

    for req_path, team in requirements:
        entry = {
            "id": req_path.stem,
            "team": team,
            "category": req_path.parent.name,
            "file": str(req_path.relative_to(REPO_ROOT)),
            "format": req_path.suffix[1:],
        }

        if req_path.suffix == ".json":
            try:
                data = json.loads(req_path.read_text(encoding="utf-8"))
                entry["title"] = data.get("title", "")
                entry["priority"] = data.get("category", {}).get("priority", "")
                entry["status"] = data.get("metadata", {}).get("status", "")
            except (json.JSONDecodeError, KeyError):
                pass
        elif req_path.suffix == ".md":
            content = req_path.read_text(encoding="utf-8")
            title_match = re.search(r"## Title\s*\n+(.+)", content)
            if title_match:
                entry["title"] = title_match.group(1).strip()
            priority_match = re.search(r"\*\*Priority:\*\*\s*(.+)", content)
            if priority_match:
                entry["priority"] = priority_match.group(1).strip()
            status_match = re.search(r"\*Status:\s*(.+?)\*", content)
            if status_match:
                entry["status"] = status_match.group(1).strip()

        index["requirements"].append(entry)

    output_path.write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"  JSON index:       {output_path}")


def generate_validation_report(results: list[ValidationResult], output_path: Path):
    """Generate a validation report."""
    lines = []
    lines.append("# Validation Report")
    lines.append("")
    lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    total = len(results)
    passed = sum(1 for r in results if r.passed)
    with_warnings = sum(1 for r in results if r.warnings and r.passed)
    failed = total - passed

    lines.append(f"| Metric | Count |")
    lines.append(f"|--------|-------|")
    lines.append(f"| Total requirements | {total} |")
    lines.append(f"| Passed | {passed} |")
    lines.append(f"| Passed with warnings | {with_warnings} |")
    lines.append(f"| Failed | {failed} |")
    lines.append("")

    if failed > 0:
        lines.append("## Failures")
        lines.append("")
        for r in results:
            if not r.passed:
                rel = r.file_path.relative_to(REPO_ROOT)
                lines.append(f"### `{rel}`")
                for err in r.errors:
                    lines.append(f"- **ERROR:** {err}")
                for warn in r.warnings:
                    lines.append(f"- **WARN:** {warn}")
                lines.append("")

    if with_warnings > 0:
        lines.append("## Warnings")
        lines.append("")
        for r in results:
            if r.passed and r.warnings:
                rel = r.file_path.relative_to(REPO_ROOT)
                lines.append(f"### `{rel}`")
                for warn in r.warnings:
                    lines.append(f"- **WARN:** {warn}")
                lines.append("")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Validation report: {output_path}")


# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Build AI Datacenter Network Requirements Package")
    parser.add_argument("--validate-only", action="store_true", help="Only run validation, don't build")
    parser.add_argument("--team", choices=["inferencing", "training"], help="Filter to one team")
    parser.add_argument("--format", choices=["md", "tex", "all"], default="all", help="Output format")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("AI Datacenter Network Requirements — Build Package")
    print("=" * 60)
    print()

    # Collect requirements
    print("Collecting requirement files...")
    requirements = collect_requirements(args.team)
    print(f"  Found {len(requirements)} requirement file(s)")
    print()

    if not requirements:
        print("No requirement files found. Files must:")
        print("  - Be located under teams/{inferencing,training}/{category}/")
        print("  - Have filenames starting with 'REQ-'")
        print("  - Use .md or .json extension")
        sys.exit(0)

    # Validate
    print("Running validation...")
    results = []
    for req_path, team in requirements:
        if req_path.suffix == ".md":
            results.append(validate_requirement_md(req_path))
        elif req_path.suffix == ".json":
            results.append(validate_requirement_json(req_path))

    generate_validation_report(results, OUTPUT_DIR / "validation-report.md")

    failed = sum(1 for r in results if not r.passed)
    if failed > 0:
        print(f"\n  WARNING: {failed} requirement(s) failed validation.")
        print("  See output/validation-report.md for details.")

    if args.validate_only:
        sys.exit(1 if failed > 0 else 0)

    # Build outputs
    print("\nBuilding package...")
    if args.format in ("md", "all"):
        generate_markdown_package(requirements, OUTPUT_DIR / "requirements-package.md")
    if args.format in ("tex", "all"):
        generate_latex_package(requirements, OUTPUT_DIR / "requirements-package.tex")
    generate_index(requirements, OUTPUT_DIR / "requirements-index.json")

    print("\nDone!")
    if failed > 0:
        print(f"Note: {failed} file(s) have validation errors — review before submission.")


if __name__ == "__main__":
    main()
