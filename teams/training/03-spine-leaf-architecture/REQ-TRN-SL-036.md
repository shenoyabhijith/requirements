# Requirement: REQ-TRN-SL-036

## Title

Topology Records for Training Cluster Construction and Operations

## Requirement Statement

Topology records for training clusters **SHALL** be maintained as part of construction turnover and ongoing operations documentation.

## Rationale

At 20,000+ GPU scale, training fabrics contain thousands of switches, links, and patch connections. Without accurate, maintained topology records, troubleshooting failures, planning expansions, and validating designs become error-prone and time-consuming. Topology documentation that is delivered at construction turnover and kept current during operations enables faster incident response and reliable capacity planning.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Medium
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Documentation scope | All leaf switches, spine switches, super-spine switches (if present), inter-tier links, and patch panel connections |
| Delivery milestone | Construction turnover for each pod or deployment unit |
| Update frequency | Within 5 business days of any topology change |
| Format | Machine-readable format (YAML, JSON, or equivalent) in addition to human-readable diagrams |
| Accuracy validation | Topology records shall be verified against live fabric state at each expansion milestone |

## Compliance Criteria

1. **Full Compliance:** Vendor delivers machine-readable and human-readable topology records at construction turnover for each deployment unit, maintains updates within 5 business days of changes, and validates records against live fabric state at each expansion milestone.
2. **Partial Compliance:** Vendor delivers topology records at construction turnover but does not maintain a machine-readable format, or updates lag beyond 5 business days.
3. **Non-Compliance:** Vendor does not deliver topology records at construction turnover, or records are not maintained after initial delivery.

## Dependencies

- REQ-TRN-SL-030

## References

- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
