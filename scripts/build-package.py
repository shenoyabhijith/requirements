#!/usr/bin/env python3
"""
Build Script: AI Datacenter Network Requirements Package
========================================================

Scans the teams/ directory tree for requirement files (.md and .json), validates
them, and assembles consolidated output artifacts.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
TEAMS_DIR = REPO_ROOT / "teams"
OUTPUT_DIR = REPO_ROOT / "output"

TEAM_TO_CODE = {
    "inferencing": "INF",
    "training": "TRN",
}

TEAM_TO_DISPLAY = {
    "inferencing": "Inferencing",
    "training": "Training",
}

CATEGORY_INFO = [
    ("01-network-topology", "TOPO", "Network Topology"),
    ("02-gpu-interconnect", "GPU", "GPU Interconnect"),
    ("03-spine-leaf-architecture", "SL", "Spine-Leaf Architecture"),
    ("04-switching-fabric", "SF", "Switching Fabric"),
    ("05-routing-protocols", "RT", "Routing Protocols"),
    ("06-load-balancing", "LB", "Load Balancing"),
    ("07-quality-of-service", "QOS", "Quality of Service"),
    ("08-congestion-management", "CG", "Congestion Management"),
    ("09-rdma-transport", "RDMA", "RDMA Transport"),
    ("10-network-security", "SEC", "Network Security"),
    ("11-out-of-band-management", "OOB", "Out-of-Band Management"),
    ("12-monitoring-telemetry", "MON", "Monitoring and Telemetry"),
    ("13-cabling-optics", "CAB", "Cabling and Optics"),
    ("14-power-cooling", "PWR", "Power and Cooling"),
    ("15-high-availability", "HA", "High Availability"),
    ("16-network-automation", "AUTO", "Network Automation"),
    ("17-ip-addressing", "IP", "IP Addressing"),
    ("18-storage-networking", "STOR", "Storage Networking"),
    ("19-external-connectivity", "EXT", "External Connectivity"),
    ("20-performance-testing", "PERF", "Performance Testing"),
    ("21-physical-security", "PSEC", "Physical Security"),
    ("22-fire-protection", "FIRE", "Fire Protection"),
    ("23-commissioning", "COMM", "Commissioning"),
    ("24-documentation", "DOC", "Documentation"),
    ("25-expansion", "EXP", "Expansion"),
    ("26-maintainability", "MAINT", "Maintainability"),
]

CATEGORY_DIR_TO_CODE = {directory: code for directory, code, _ in CATEGORY_INFO}
CATEGORY_DIR_TO_DOMAIN = {directory: domain for directory, _, domain in CATEGORY_INFO}
CATEGORY_CODE_TO_DIR = {code: directory for directory, code, _ in CATEGORY_INFO}
CATEGORY_CODE_TO_DOMAIN = {code: domain for _, code, domain in CATEGORY_INFO}

VALID_PRIORITIES = {"Critical", "High", "Medium", "Low"}
VALID_APPLICABILITY = {"Inferencing", "Training", "Both"}
APPLICABILITY_ALIASES = {"Both (Inferencing and Training)": "Both"}
VALID_STATUS = {"Draft", "Review", "Final"}

REQ_ID_RE = re.compile(r"^REQ-(INF|TRN)-([A-Z]{2,5})-(\d{3})$")
REQ_ID_SEARCH_RE = re.compile(r"REQ-(INF|TRN)-[A-Z]{2,4}-\d{3}")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RFC2119_RE = re.compile(r"\*\*(SHALL NOT|SHALL|SHOULD NOT|SHOULD|MAY)\*\*|\b(SHALL NOT|SHALL|SHOULD NOT|SHOULD|MAY)\b")
MEASURABLE_RE = re.compile(
    r"\b\d+(\.\d+)?\s*"
    r"(Gbps|Tbps|Mbps|Mpps|pps|KB|MB|GB|TB|W|watts|kW"
    r"|milliseconds|millisecond|microseconds|microsecond|nanoseconds|nanosecond"
    r"|ms|us|µs|ns"
    r"|seconds|minutes|hours|days"
    r"|%|:1)(?:\b|(?=\s|[,.);\-]|$))",
    re.IGNORECASE,
)
STANDARD_REF_RE = re.compile(r"\b(IEEE|IETF|RFC|OCP|DMTF|SNIA|OpenConfig)\b", re.IGNORECASE)
METADATA_LINE_RE = re.compile(r"^\*([^:]+):\s*(.+?)\*$")

VENDOR_PATTERNS = [
    re.compile(pattern, re.IGNORECASE)
    for pattern in [
        r"\bcisco\b",
        r"\barista\b",
        r"\bjuniper\b",
        r"\bnokia\b",
        r"\bbroadcom\b",
        r"\bmellanox\b",
        r"\bnexus\b",
        r"\bcatalyst\b",
        r"\bmeraki\b",
        r"\beos\b",
        r"\bcloudvision\b",
        r"\bjunos\b",
        r"\bapstra\b",
        r"\bqfx\d+\b",
        r"\bptx\d+\b",
    ]
]

PLACEHOLDER_FRAGMENTS = [
    "[REQ-ID]",
    "[Student Name]",
    "YYYY-MM-DD",
    "[Concise title",
    "[state one atomic requirement",
    "[Explain why this requirement matters",
    "[Metric 1]",
    "[Value, threshold, or range with units]",
    "[What fully meets the requirement",
    "[List related REQ-IDs",
    "[Relevant IEEE/IETF/OCP",
    "TBD",
    "TODO",
]

REQUIRED_MD_SECTIONS = [
    "Title",
    "Requirement Statement",
    "Rationale",
    "Category",
    "Technical Parameters",
    "Compliance Criteria",
    "Dependencies",
    "References",
]


@dataclass
class ValidationResult:
    file_path: Path
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.errors

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


@dataclass
class RequirementRecord:
    file_path: Path
    team_dir: str
    req_id: str
    title: str
    category_dir: str
    category_domain: str
    priority: str
    status: str
    dependencies: list[str]
    metadata_team: str
    content: str | None = None


def relative_to_repo(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def extract_md_sections(content: str) -> dict[str, str]:
    pattern = re.compile(r"^## (.+?)\n(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
    return {match.group(1).strip(): match.group(2).strip() for match in pattern.finditer(content)}


def extract_md_metadata(content: str) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in content.splitlines():
        stripped = line.strip()
        match = METADATA_LINE_RE.match(stripped)
        if match:
            metadata[match.group(1).strip().lower().replace(" ", "_")] = match.group(2).strip()
    return metadata


def parse_md_category(section: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in section.splitlines():
        match = re.match(r"- \*\*(.+?):\*\*\s*(.+)", line.strip())
        if match:
            result[match.group(1).strip().lower()] = match.group(2).strip()
    return result


def parse_md_table(section: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        columns = [column.strip() for column in stripped.strip("|").split("|")]
        if len(columns) != 2:
            continue
        if columns[0].lower() == "parameter":
            continue
        if set(columns[0]) == {"-"} and set(columns[1]) == {"-"}:
            continue
        rows.append((columns[0], columns[1]))
    return rows


def parse_md_dependencies(section: str) -> list[str]:
    dependency_ids = REQ_ID_SEARCH_RE.findall(section)
    if dependency_ids:
        return [match.group(0) if hasattr(match, "group") else "" for match in []]
    return re.findall(r"REQ-(?:INF|TRN)-[A-Z]{2,4}-\d{3}", section)


def parse_md_list(section: str) -> list[str]:
    items: list[str] = []
    for line in section.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
    return items


def sentence_count(text: str) -> int:
    return len(re.findall(r"[.!?](?:\s|$)", text))


def has_placeholder_text(text: str) -> bool:
    return any(fragment in text for fragment in PLACEHOLDER_FRAGMENTS)


def latex_escape(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "[": r"{[}",
        "]": r"{]}",
    }
    return "".join(replacements.get(char, char) for char in text)


def normalize_markdown_inline(text: str) -> str:
    escaped = latex_escape(text)
    escaped = re.sub(r"\*\*(.+?)\*\*", lambda m: r"\textbf{" + m.group(1) + "}", escaped)
    escaped = re.sub(r"\*(.+?)\*", lambda m: r"\textit{" + m.group(1) + "}", escaped)
    return escaped


def expected_codes_for_path(file_path: Path) -> tuple[str | None, str | None]:
    try:
        team_dir = file_path.parent.parent.name
        category_dir = file_path.parent.name
    except IndexError:
        return None, None
    return TEAM_TO_CODE.get(team_dir), CATEGORY_DIR_TO_CODE.get(category_dir)


def validate_path_alignment(file_path: Path, req_id: str, result: ValidationResult) -> None:
    match = REQ_ID_RE.match(req_id)
    if not match:
        return
    team_code, category_code = match.group(1), match.group(2)
    expected_team_code, expected_category_code = expected_codes_for_path(file_path)
    if expected_team_code and team_code != expected_team_code:
        result.error(
            f"REQ-ID team code '{team_code}' does not match directory '{file_path.parent.parent.name}'"
        )
    if expected_category_code and category_code != expected_category_code:
        result.error(
            f"REQ-ID category code '{category_code}' does not match directory '{file_path.parent.name}'"
        )


def validate_statement(statement: str, result: ValidationResult) -> None:
    if not statement:
        result.error("Requirement Statement section is empty")
        return
    if not RFC2119_RE.search(statement):
        result.error("Requirement statement must use RFC 2119 language (SHALL/SHOULD/MAY)")
    if not MEASURABLE_RE.search(statement):
        result.warn("Requirement statement lacks an obvious quantitative threshold with units")
    for pattern in VENDOR_PATTERNS:
        if pattern.search(statement):
            result.error(f"Vendor-specific term found in requirement statement: '{pattern.pattern}'")


def validate_metadata(metadata: dict[str, str], file_path: Path, result: ValidationResult) -> None:
    required = {"author", "team", "date_created", "last_updated", "status"}
    missing = required - set(metadata)
    for field in sorted(missing):
        result.error(f"Missing metadata field: '{field}'")
    if not metadata:
        return

    team = metadata.get("team", "")
    status = metadata.get("status", "")
    if team and team not in VALID_APPLICABILITY - {"Both"}:
        result.error(f"Invalid Team metadata value: '{team}'")
    expected_team = TEAM_TO_DISPLAY.get(file_path.parent.parent.name)
    if team and expected_team and team != expected_team:
        result.error(f"Metadata team '{team}' does not match directory '{file_path.parent.parent.name}'")
    if metadata.get("date_created") and not DATE_RE.match(metadata["date_created"]):
        result.error("Date Created must be in YYYY-MM-DD format")
    if metadata.get("last_updated") and not DATE_RE.match(metadata["last_updated"]):
        result.error("Last Updated must be in YYYY-MM-DD format")
    if status and status not in VALID_STATUS:
        result.error(f"Invalid Status metadata value: '{status}'")


def build_md_record(file_path: Path, content: str, sections: dict[str, str], metadata: dict[str, str]) -> RequirementRecord | None:
    req_id_match = re.search(r"^# Requirement:\s*(REQ-(?:INF|TRN)-[A-Z]{2,5}-\d{3})\s*$", content, re.MULTILINE)
    if not req_id_match:
        return None
    req_id = req_id_match.group(1)
    category = parse_md_category(sections.get("Category", ""))
    dependencies_section = sections.get("Dependencies", "")
    dependencies = re.findall(r"REQ-(?:INF|TRN)-[A-Z]{2,4}-\d{3}", dependencies_section)
    title = sections.get("Title", "").strip().splitlines()[0] if sections.get("Title", "").strip() else ""
    return RequirementRecord(
        file_path=file_path,
        team_dir=file_path.parent.parent.name,
        req_id=req_id,
        title=title,
        category_dir=file_path.parent.name,
        category_domain=category.get("domain", ""),
        priority=category.get("priority", ""),
        status=metadata.get("status", ""),
        dependencies=dependencies,
        metadata_team=metadata.get("team", ""),
        content=content,
    )


def validate_requirement_md(file_path: Path) -> ValidationResult:
    result = ValidationResult(file_path)
    content = file_path.read_text(encoding="utf-8")
    sections = extract_md_sections(content)
    metadata = extract_md_metadata(content)

    req_id_match = re.search(r"^# Requirement:\s*(REQ-(?:INF|TRN)-[A-Z]{2,5}-\d{3})\s*$", content, re.MULTILINE)
    if not req_id_match:
        result.error("Missing or invalid requirement header (expected '# Requirement: REQ-{INF|TRN}-{CAT}-{NNN}')")
        req_id = ""
    else:
        req_id = req_id_match.group(1)
        if file_path.stem != req_id:
            result.error(f"Filename '{file_path.stem}' does not match in-file REQ-ID '{req_id}'")
        validate_path_alignment(file_path, req_id, result)

    for section in REQUIRED_MD_SECTIONS:
        if section not in sections:
            result.error(f"Missing required section: '{section}'")

    title = sections.get("Title", "").strip()
    if not title:
        result.error("Title section is empty")
    elif has_placeholder_text(title):
        result.error("Title contains placeholder text")
    elif len(title) < 10:
        result.warn("Title is very short — consider making it more descriptive")

    statement = sections.get("Requirement Statement", "").strip()
    validate_statement(statement, result)

    rationale = sections.get("Rationale", "").strip()
    if not rationale:
        result.error("Rationale section is empty")
    elif has_placeholder_text(rationale):
        result.error("Rationale contains placeholder text")
    elif sentence_count(rationale) < 2:
        result.warn("Rationale should usually be at least 2 sentences")

    category = parse_md_category(sections.get("Category", ""))
    domain = category.get("domain", "")
    priority = category.get("priority", "")
    applicability = category.get("applicability", "")
    applicability = APPLICABILITY_ALIASES.get(applicability, applicability)
    expected_domain = CATEGORY_DIR_TO_DOMAIN.get(file_path.parent.name)
    if not domain:
        result.error("Category Domain is missing")
    elif expected_domain and domain != expected_domain:
        result.error(f"Category Domain '{domain}' does not match directory '{file_path.parent.name}'")
    if priority and priority not in VALID_PRIORITIES:
        result.error(f"Invalid Priority value: '{priority}'")
    if applicability and applicability not in VALID_APPLICABILITY:
        result.error(f"Invalid Applicability value: '{applicability}'")

    technical_rows = parse_md_table(sections.get("Technical Parameters", ""))
    if not technical_rows:
        result.error("Technical Parameters table must contain at least one non-header row")
    elif any(has_placeholder_text(" ".join(row)) for row in technical_rows):
        result.error("Technical Parameters table contains placeholder text")

    compliance = sections.get("Compliance Criteria", "")
    if "**Full Compliance:**" not in compliance:
        result.error("Compliance Criteria must include 'Full Compliance'")
    if "**Partial Compliance:**" not in compliance:
        result.error("Compliance Criteria must include 'Partial Compliance'")
    if "**Non-Compliance:**" not in compliance:
        result.error("Compliance Criteria must include 'Non-Compliance'")

    dependencies_section = sections.get("Dependencies", "").strip()
    if not dependencies_section:
        result.error("Dependencies section is empty")
    elif has_placeholder_text(dependencies_section):
        result.error("Dependencies section contains placeholder text")
    elif not re.search(r"\bNone\b", dependencies_section, re.IGNORECASE) and not re.search(
        r"REQ-(?:INF|TRN)-[A-Z]{2,4}-\d{3}",
        dependencies_section,
    ):
        result.warn("Dependencies section should list REQ-IDs or explicitly say 'None'")

    references_section = sections.get("References", "").strip()
    references_items = parse_md_list(references_section)
    if not references_items:
        result.error("References section must include at least one item")
    elif has_placeholder_text(references_section):
        result.error("References section contains placeholder text")
    elif not any(STANDARD_REF_RE.search(item) for item in references_items):
        result.warn("References do not include an obvious standards-oriented source")

    if has_placeholder_text(content):
        result.error("Placeholder text remains in the file")

    validate_metadata(metadata, file_path, result)

    if len(content) < 700:
        result.warn("Requirement appears short for the full template — review for completeness")

    return result


def validate_requirement_json(file_path: Path) -> ValidationResult:
    result = ValidationResult(file_path)
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        result.error(f"Invalid JSON: {exc}")
        return result

    required_fields = [
        "requirement_id",
        "title",
        "statement",
        "rationale",
        "category",
        "technical_parameters",
        "compliance_criteria",
        "dependencies",
        "references",
        "metadata",
    ]
    for field in required_fields:
        if field not in data:
            result.error(f"Missing required field: '{field}'")

    req_id = str(data.get("requirement_id", ""))
    if not REQ_ID_RE.match(req_id):
        result.error(f"Invalid requirement_id format: '{req_id}'")
    elif file_path.stem != req_id:
        result.error(f"Filename '{file_path.stem}' does not match requirement_id '{req_id}'")
    else:
        validate_path_alignment(file_path, req_id, result)

    title = str(data.get("title", "")).strip()
    if len(title) < 10:
        result.error("Title must be at least 10 characters")
    if has_placeholder_text(title):
        result.error("Title contains placeholder text")

    statement = str(data.get("statement", "")).strip()
    validate_statement(statement, result)

    rationale = str(data.get("rationale", "")).strip()
    if len(rationale) < 50:
        result.error("Rationale must be at least 50 characters")
    elif sentence_count(rationale) < 2:
        result.warn("Rationale should usually be at least 2 sentences")

    category = data.get("category", {})
    if not isinstance(category, dict):
        result.error("category must be an object")
    else:
        expected_domain = CATEGORY_DIR_TO_DOMAIN.get(file_path.parent.name)
        if category.get("domain") != expected_domain:
            result.error(f"Category domain '{category.get('domain')}' does not match directory '{file_path.parent.name}'")
        if category.get("priority") not in VALID_PRIORITIES:
            result.error(f"Invalid priority value: '{category.get('priority')}'")
        raw_applicability = category.get("applicability", "")
        if APPLICABILITY_ALIASES.get(raw_applicability, raw_applicability) not in VALID_APPLICABILITY:
            result.error(f"Invalid applicability value: '{raw_applicability}'")

    parameters = data.get("technical_parameters", [])
    if not isinstance(parameters, list) or not parameters:
        result.error("technical_parameters must be a non-empty array")
    else:
        for entry in parameters:
            if not isinstance(entry, dict) or not entry.get("parameter") or not entry.get("specification"):
                result.error("Each technical parameter must include non-empty 'parameter' and 'specification'")

    compliance = data.get("compliance_criteria", {})
    if not isinstance(compliance, dict):
        result.error("compliance_criteria must be an object")
    else:
        for field in ("full", "partial", "non_compliance"):
            if not str(compliance.get(field, "")).strip():
                result.error(f"compliance_criteria.{field} must be non-empty")

    dependencies = data.get("dependencies", [])
    if not isinstance(dependencies, list):
        result.error("dependencies must be an array")
    else:
        for dependency in dependencies:
            if dependency != "None" and not REQ_ID_RE.match(str(dependency)):
                result.warn(f"Dependency '{dependency}' does not match REQ-ID format")

    references = data.get("references", [])
    if not isinstance(references, list) or not references:
        result.error("references must be a non-empty array")
    elif not any(STANDARD_REF_RE.search(str(reference)) for reference in references):
        result.warn("References do not include an obvious standards-oriented source")

    metadata = data.get("metadata", {})
    if not isinstance(metadata, dict):
        result.error("metadata must be an object")
    else:
        if metadata.get("team") not in {"Inferencing", "Training"}:
            result.error(f"Invalid metadata.team value: '{metadata.get('team')}'")
        expected_team = TEAM_TO_DISPLAY.get(file_path.parent.parent.name)
        if metadata.get("team") and expected_team and metadata.get("team") != expected_team:
            result.error(f"Metadata team '{metadata.get('team')}' does not match directory '{file_path.parent.parent.name}'")
        if not DATE_RE.match(str(metadata.get("date_created", ""))):
            result.error("metadata.date_created must be in YYYY-MM-DD format")
        if not DATE_RE.match(str(metadata.get("last_updated", ""))):
            result.error("metadata.last_updated must be in YYYY-MM-DD format")
        if metadata.get("status") not in VALID_STATUS:
            result.error(f"Invalid metadata.status value: '{metadata.get('status')}'")

    if has_placeholder_text(json.dumps(data)):
        result.error("Placeholder text remains in the JSON requirement")

    return result


def load_requirement_record(file_path: Path) -> RequirementRecord | None:
    if file_path.suffix == ".md":
        content = file_path.read_text(encoding="utf-8")
        sections = extract_md_sections(content)
        metadata = extract_md_metadata(content)
        return build_md_record(file_path, content, sections, metadata)

    if file_path.suffix == ".json":
        data = json.loads(file_path.read_text(encoding="utf-8"))
        return RequirementRecord(
            file_path=file_path,
            team_dir=file_path.parent.parent.name,
            req_id=str(data.get("requirement_id", "")),
            title=str(data.get("title", "")),
            category_dir=file_path.parent.name,
            category_domain=str(data.get("category", {}).get("domain", "")),
            priority=str(data.get("category", {}).get("priority", "")),
            status=str(data.get("metadata", {}).get("status", "")),
            dependencies=[str(item) for item in data.get("dependencies", []) if str(item)],
            metadata_team=str(data.get("metadata", {}).get("team", "")),
            content=None,
        )

    return None


def collect_requirements(team_filter: str | None = None) -> list[tuple[Path, str]]:
    files: list[tuple[Path, str]] = []
    for team_dir in TEAM_TO_CODE:
        if team_filter and team_dir != team_filter:
            continue
        for category_dir, _, _ in CATEGORY_INFO:
            category_path = TEAMS_DIR / team_dir / category_dir
            if not category_path.is_dir():
                continue
            for requirement_path in sorted(category_path.glob("REQ-*")):
                if requirement_path.suffix in {".md", ".json"}:
                    files.append((requirement_path, team_dir))
    return files


def apply_cross_reference_checks(records: list[RequirementRecord], results_by_path: dict[Path, ValidationResult]) -> None:
    id_to_paths: dict[str, list[Path]] = {}
    for record in records:
        id_to_paths.setdefault(record.req_id, []).append(record.file_path)

    for req_id, paths in id_to_paths.items():
        if req_id and len(paths) > 1:
            for path in paths:
                results_by_path[path].error(f"Duplicate REQ-ID detected: '{req_id}'")

    all_ids = set(id_to_paths)
    for record in records:
        for dependency in record.dependencies:
            if dependency == "None":
                continue
            if not REQ_ID_RE.match(dependency):
                results_by_path[record.file_path].warn(f"Dependency '{dependency}' does not match REQ-ID format")
            elif dependency not in all_ids:
                results_by_path[record.file_path].warn(
                    f"Dependency '{dependency}' does not exist in the current repository"
                )


def render_requirement_latex(file_path: Path) -> str:
    if file_path.suffix == ".json":
        data = json.loads(file_path.read_text(encoding="utf-8"))
        req_id = str(data.get("requirement_id", ""))
        title = str(data.get("title", ""))
        statement = str(data.get("statement", ""))
        rationale = str(data.get("rationale", ""))
        category = data.get("category", {})
        technical_rows = [
            (str(item.get("parameter", "")), str(item.get("specification", "")))
            for item in data.get("technical_parameters", [])
        ]
        compliance = data.get("compliance_criteria", {})
        dependencies = [str(item) for item in data.get("dependencies", [])] or ["None"]
        references = [str(item) for item in data.get("references", [])] or ["None"]
        metadata = data.get("metadata", {})
    else:
        content = file_path.read_text(encoding="utf-8")
        sections = extract_md_sections(content)
        metadata = extract_md_metadata(content)
        req_id_match = re.search(r"^# Requirement:\s*(REQ-(?:INF|TRN)-[A-Z]{2,5}-\d{3})\s*$", content, re.MULTILINE)
        req_id = req_id_match.group(1) if req_id_match else file_path.stem
        title = sections.get("Title", "").strip()
        statement = sections.get("Requirement Statement", "").strip()
        rationale = sections.get("Rationale", "").strip()
        category = parse_md_category(sections.get("Category", ""))
        technical_rows = parse_md_table(sections.get("Technical Parameters", ""))
        dependencies = parse_md_list(sections.get("Dependencies", "")) or ["None"]
        references = parse_md_list(sections.get("References", "")) or ["None"]
        compliance_section = sections.get("Compliance Criteria", "")
        compliance = {
            "full": re.search(r"\*\*Full Compliance:\*\*\s*(.+)", compliance_section),
            "partial": re.search(r"\*\*Partial Compliance:\*\*\s*(.+)", compliance_section),
            "non_compliance": re.search(r"\*\*Non-Compliance:\*\*\s*(.+)", compliance_section),
        }
        compliance = {
            "full": compliance["full"].group(1).strip() if compliance["full"] else "",
            "partial": compliance["partial"].group(1).strip() if compliance["partial"] else "",
            "non_compliance": compliance["non_compliance"].group(1).strip() if compliance["non_compliance"] else "",
        }

    lines = []
    lines.append(rf"\subsubsection*{{REQ-ID: {latex_escape(req_id)}}}")
    lines.append(rf"\paragraph{{Title}} {normalize_markdown_inline(title)}")
    lines.append(rf"\paragraph{{Requirement Statement}} {normalize_markdown_inline(statement)}")
    lines.append(rf"\paragraph{{Rationale}} {normalize_markdown_inline(rationale)}")
    lines.append(r"\paragraph{Category}")
    lines.append(r"\begin{itemize}[leftmargin=1.5em]")
    lines.append(rf"  \item \textbf{{Domain:}} {latex_escape(str(category.get('domain', '')))}")
    lines.append(rf"  \item \textbf{{Priority:}} {latex_escape(str(category.get('priority', '')))}")
    lines.append(rf"  \item \textbf{{Applicability:}} {latex_escape(str(category.get('applicability', '')))}")
    lines.append(r"\end{itemize}")
    lines.append(r"\paragraph{Technical Parameters}")
    lines.append(r"\begin{longtable}{p{0.32\textwidth} p{0.60\textwidth}}")
    lines.append(r"\toprule")
    lines.append(r"\textbf{Parameter} & \textbf{Specification} \\")
    lines.append(r"\midrule")
    for parameter, specification in technical_rows:
        lines.append(rf"{latex_escape(parameter)} & {latex_escape(specification)} \\")
    lines.append(r"\bottomrule")
    lines.append(r"\end{longtable}")
    lines.append(r"\paragraph{Compliance Criteria}")
    lines.append(r"\begin{enumerate}[leftmargin=1.5em]")
    lines.append(rf"  \item \textbf{{Full Compliance:}} {latex_escape(str(compliance.get('full', '')))}")
    lines.append(rf"  \item \textbf{{Partial Compliance:}} {latex_escape(str(compliance.get('partial', '')))}")
    lines.append(rf"  \item \textbf{{Non-Compliance:}} {latex_escape(str(compliance.get('non_compliance', '')))}")
    lines.append(r"\end{enumerate}")
    lines.append(r"\paragraph{Dependencies}")
    lines.append(r"\begin{itemize}[leftmargin=1.5em]")
    for item in dependencies:
        lines.append(rf"  \item {latex_escape(item)}")
    lines.append(r"\end{itemize}")
    lines.append(r"\paragraph{References}")
    lines.append(r"\begin{itemize}[leftmargin=1.5em]")
    for item in references:
        lines.append(rf"  \item {latex_escape(item)}")
    lines.append(r"\end{itemize}")
    lines.append(r"\vspace{0.5em}")
    lines.append(rf"\noindent\textit{{Author: {latex_escape(str(metadata.get('author', '')))}}}\\")
    lines.append(rf"\textit{{Team: {latex_escape(str(metadata.get('team', '')))}}}\\")
    lines.append(rf"\textit{{Date Created: {latex_escape(str(metadata.get('date_created', '')))}}}\\")
    lines.append(rf"\textit{{Last Updated: {latex_escape(str(metadata.get('last_updated', '')))}}}\\")
    lines.append(rf"\textit{{Status: {latex_escape(str(metadata.get('status', '')))}}}")
    return "\n".join(lines)


def generate_markdown_package(requirements: list[tuple[Path, str]], output_path: Path) -> None:
    lines = [
        "# AI Datacenter Network Infrastructure Requirements Package",
        "",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"**Total Requirements:** {len(requirements)}",
        "**Scope:** Network infrastructure supporting 20,000 NVIDIA GPUs",
        "**Prepared by:** SMU Network Engineering Special Topics — Spring 2026",
        "",
        "---",
        "",
        "## Table of Contents",
        "",
    ]

    current_team = None
    current_category = None
    for req_path, team_dir in requirements:
        category_dir = req_path.parent.name
        if team_dir != current_team:
            current_team = team_dir
            lines.append(f"### {TEAM_TO_DISPLAY[team_dir]} Team")
            lines.append("")
            current_category = None
        if category_dir != current_category:
            current_category = category_dir
            lines.append(f"#### {CATEGORY_DIR_TO_DOMAIN.get(category_dir, category_dir)}")
            lines.append("")
        lines.append(f"- [{req_path.stem}](#{req_path.stem.lower()})")

    lines.extend(["", "---", ""])
    current_team = None
    current_category = None
    for req_path, team_dir in requirements:
        category_dir = req_path.parent.name
        if team_dir != current_team:
            current_team = team_dir
            lines.append(f"# {TEAM_TO_DISPLAY[team_dir]} Team Requirements")
            lines.append("")
        if category_dir != current_category:
            current_category = category_dir
            lines.append(f"## {CATEGORY_DIR_TO_DOMAIN.get(category_dir, category_dir)}")
            lines.append("")
        lines.append(req_path.read_text(encoding="utf-8"))
        lines.extend(["", "---", ""])

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Markdown package: {output_path}")


def generate_latex_package(requirements: list[tuple[Path, str]], output_path: Path) -> None:
    lines = [
        r"\documentclass[11pt,letterpaper]{article}",
        r"\usepackage[margin=1in]{geometry}",
        r"\usepackage{longtable}",
        r"\usepackage{booktabs}",
        r"\usepackage{hyperref}",
        r"\usepackage{enumitem}",
        r"\usepackage{fancyhdr}",
        r"\usepackage{xcolor}",
        r"\usepackage{titlesec}",
        "",
        r"\pagestyle{fancy}",
        r"\fancyhead[L]{AI Datacenter Network Requirements}",
        r"\fancyhead[R]{SMU Network Engineering}",
        r"\fancyfoot[C]{\thepage}",
        "",
        r"\title{AI Datacenter Network Infrastructure\\Requirements Package}",
        r"\author{SMU Network Engineering Special Topics --- Spring 2026}",
        r"\date{\today}",
        "",
        r"\begin{document}",
        r"\maketitle",
        r"\tableofcontents",
        r"\newpage",
        "",
    ]

    current_team = None
    current_category = None
    for req_path, team_dir in requirements:
        category_dir = req_path.parent.name
        if team_dir != current_team:
            current_team = team_dir
            lines.append(rf"\section{{{latex_escape(TEAM_TO_DISPLAY[team_dir])} Team Requirements}}")
            lines.append("")
        if category_dir != current_category:
            current_category = category_dir
            lines.append(rf"\subsection{{{latex_escape(CATEGORY_DIR_TO_DOMAIN.get(category_dir, category_dir))}}}")
            lines.append("")
        lines.append(render_requirement_latex(req_path))
        lines.extend(["", r"\bigskip", ""])

    lines.append(r"\end{document}")
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  LaTeX package:    {output_path}")


def compile_latex_to_pdf(tex_path: Path) -> None:
    """Compile a .tex file to PDF using pdflatex (run twice for TOC)."""
    if not shutil.which("pdflatex"):
        print("  WARNING: pdflatex not found — skipping PDF generation.")
        print("  Install texlive (e.g., apt install texlive-latex-base) to enable PDF output.")
        return
    output_dir = tex_path.parent
    cmd = [
        "pdflatex", "-interaction=batchmode",
        "-output-directory", str(output_dir), str(tex_path),
    ]
    # Two passes: first builds .aux/.toc, second resolves references.
    for pass_num in (1, 2):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            print(f"  WARNING: pdflatex pass {pass_num} timed out after 120 seconds — skipping PDF.")
            return
        if result.returncode != 0 and pass_num == 2:
            print(f"  WARNING: pdflatex exited with code {result.returncode}.")
            print(f"  Check {output_dir / tex_path.stem}.log for details.")
            return
    pdf_path = output_dir / tex_path.with_suffix(".pdf").name
    if pdf_path.exists():
        print(f"  PDF package:      {pdf_path}")
    else:
        print("  WARNING: PDF file was not created. Check the LaTeX log for errors.")


def generate_index(records: list[RequirementRecord], output_path: Path) -> None:
    index = {
        "generated": datetime.now().isoformat(),
        "total_requirements": len(records),
        "requirements": [],
    }
    for record in records:
        index["requirements"].append(
            {
                "id": record.req_id,
                "team": record.team_dir,
                "category": record.category_dir,
                "domain": record.category_domain,
                "title": record.title,
                "priority": record.priority,
                "status": record.status,
                "dependencies": record.dependencies,
                "file": relative_to_repo(record.file_path),
                "format": record.file_path.suffix[1:],
            }
        )
    output_path.write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"  JSON index:       {output_path}")


def generate_validation_report(results: list[ValidationResult], output_path: Path) -> None:
    total = len(results)
    failed = sum(1 for result in results if not result.passed)
    with_warnings = sum(1 for result in results if result.passed and result.warnings)
    passed_clean = sum(1 for result in results if result.passed and not result.warnings)

    lines = [
        "# Validation Report",
        "",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "| Metric | Count |",
        "|--------|-------|",
        f"| Total requirements | {total} |",
        f"| Passed cleanly | {passed_clean} |",
        f"| Passed with warnings | {with_warnings} |",
        f"| Failed | {failed} |",
        "",
    ]

    if failed:
        lines.extend(["## Failures", ""])
        for result in results:
            if not result.passed:
                lines.append(f"### `{relative_to_repo(result.file_path)}`")
                for error in result.errors:
                    lines.append(f"- **ERROR:** {error}")
                for warning in result.warnings:
                    lines.append(f"- **WARN:** {warning}")
                lines.append("")

    if any(result.warnings for result in results):
        lines.extend(["## Warnings", ""])
        for result in results:
            if result.warnings:
                lines.append(f"### `{relative_to_repo(result.file_path)}`")
                for warning in result.warnings:
                    lines.append(f"- **WARN:** {warning}")
                lines.append("")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Validation report: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build AI Datacenter Network Requirements Package")
    parser.add_argument("--validate-only", action="store_true", help="Only run validation, don't build")
    parser.add_argument("--team", choices=sorted(TEAM_TO_CODE), help="Filter to one team")
    parser.add_argument("--format", choices=["md", "tex", "all"], default="all", help="Output format")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("AI Datacenter Network Requirements — Build Package")
    print("=" * 60)
    print()

    print("Collecting requirement files...")
    requirements = collect_requirements(args.team)
    print(f"  Found {len(requirements)} requirement file(s)")
    print()

    if not requirements:
        print("No requirement files found. Files must be named REQ-*.md or REQ-*.json under teams/.")
        sys.exit(0)

    print("Running validation...")
    results: list[ValidationResult] = []
    results_by_path: dict[Path, ValidationResult] = {}
    records: list[RequirementRecord] = []

    for req_path, _team_dir in requirements:
        if req_path.suffix == ".md":
            result = validate_requirement_md(req_path)
        else:
            result = validate_requirement_json(req_path)
        results.append(result)
        results_by_path[req_path] = result

        record = load_requirement_record(req_path)
        if record:
            records.append(record)

    apply_cross_reference_checks(records, results_by_path)

    generate_validation_report(results, OUTPUT_DIR / "validation-report.md")

    failed = sum(1 for result in results if not result.passed)
    if failed:
        print(f"  WARNING: {failed} requirement(s) failed validation.")
        print("  See output/validation-report.md for details.")
    else:
        print("  All requirement files passed validation.")

    if args.validate_only:
        sys.exit(1 if failed else 0)

    print("\nBuilding package...")
    if args.format in {"md", "all"}:
        generate_markdown_package(requirements, OUTPUT_DIR / "requirements-package.md")
    if args.format in {"tex", "all"}:
        tex_path = OUTPUT_DIR / "requirements-package.tex"
        generate_latex_package(requirements, tex_path)
        compile_latex_to_pdf(tex_path)
    generate_index(records, OUTPUT_DIR / "requirements-index.json")

    print("\nDone!")
    if failed:
        print("Note: some files have validation errors and should be fixed before submission.")


if __name__ == "__main__":
    main()
