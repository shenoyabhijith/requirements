# Requirement: REQ-TRN-EXP-001

## Title

Phased Facility Expansion from 20,000 to 30,000 GPUs

## Requirement Statement

The facility **SHALL** be designed to support phased expansion at the facility infrastructure level from an initial capacity of 20,000 GPUs to a minimum of 30,000 GPUs without requiring replacement of previously installed core infrastructure.

## Rationale

AI compute demand grows rapidly and unpredictably. A facility that cannot expand beyond its initial GPU count forces a costly greenfield build or a disruptive retrofit. Designing for phased growth from the outset protects capital investment, shortens time-to-capacity for future phases, and ensures the facility remains viable as workload requirements increase.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU capacity | 20,000 GPUs |
| Minimum expanded GPU capacity | 30,000 GPUs |
| Core infrastructure reuse | 100% of initially installed core infrastructure remains operational during and after expansion |
| Expansion phases supported | Minimum of 2 discrete phases beyond initial deployment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a facility design that accommodates growth from 20,000 to at least 30,000 GPUs in defined phases, with documentation showing that core infrastructure installed in the initial phase remains in place and operational throughout expansion.
2. **Partial Compliance:** Vendor supports expansion to 30,000 GPUs but requires replacement or significant modification of some initially installed core infrastructure.
3. **Non-Compliance:** Vendor design does not support expansion beyond 20,000 GPUs, or expansion requires a full facility redesign.

## Dependencies

- REQ-TRN-EXP-002
- REQ-TRN-EXP-005

## References

- Uptime Institute Tier Standard: Topology
- ASHRAE TC 9.9 (Thermal Guidelines for Data Processing Environments)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
