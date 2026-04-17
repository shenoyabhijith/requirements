# Requirement: REQ-TRN-SL-005

## Title

Repeatable Modular Leaf Switch Block Pattern

## Requirement Statement

Leaf switch blocks **SHALL** be deployed in a repeatable modular pattern to support phased construction, phased commissioning, and phased expansion, with each block containing a consistent number of leaf switches, uplink ports, and GPU compute node connections.

## Rationale

Repeatable building blocks simplify procurement, construction sequencing, acceptance testing, and operational procedures. When every pod follows the same physical and logical pattern, commissioning time decreases, spare parts inventory is simplified, and operational staff can apply uniform troubleshooting and maintenance procedures. Inconsistent pod designs increase training time, error rates, and spare parts complexity.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Leaf block composition | Defined number of leaf switches per block (consistent across all blocks) |
| Uplink consistency | Same number and speed of spine uplinks per leaf switch across all blocks |
| GPU compute node density | Consistent port count and connectivity model per block |
| Commissioning procedure | Standardized acceptance test applicable to every block without modification |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor documents a repeatable leaf switch block design with consistent leaf count, uplink count, and compute node connectivity, and provides a standardized commissioning procedure that applies to all blocks without modification.
2. **Partial Compliance:** Vendor provides a repeatable block design but permits minor variations (e.g., different optic types across phases) with documented justification.
3. **Non-Compliance:** Vendor proposes inconsistent or ad hoc leaf block designs that vary in switch count, uplink capacity, or connectivity model between deployment phases.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-003

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
