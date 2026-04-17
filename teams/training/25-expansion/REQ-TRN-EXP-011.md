# Requirement: REQ-TRN-EXP-011

## Title

Expansion Design Preserves Fault-Domain Boundaries and Service Availability

## Requirement Statement

The expansion design **SHALL** preserve existing fault-domain boundaries so that a failure within an expansion zone does not propagate to any existing production fault domain, and **SHALL** maintain the documented service availability target throughout expansion activities.

## Rationale

Fault-domain boundaries are the primary mechanism for containing blast radius during equipment failures, power events, or cooling losses. If expansion work merges or weakens these boundaries, a single failure can cascade across a larger number of GPUs than the original design intended. Preserving fault isolation during and after expansion protects production workloads and maintains the availability guarantees that operations depend on.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fault-domain preservation | 100% of existing fault-domain boundaries maintained during and after expansion |
| Cross-domain failure isolation | Zero single points of failure shared between expansion zones and existing production fault domains |
| Availability target | Facility availability **SHALL NOT** drop below 99.99% during expansion activities |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that all existing fault-domain boundaries are preserved during and after expansion, that no single points of failure are shared between expansion and production zones, and that facility availability remains at or above 99.99%.
2. **Partial Compliance:** Vendor preserves most fault-domain boundaries but introduces limited shared dependencies, or availability drops below 99.99% for documented, time-limited periods.
3. **Non-Compliance:** Vendor expansion design merges fault domains, introduces shared single points of failure between expansion and production zones, or does not address availability during expansion.

## Dependencies

- REQ-TRN-EXP-004
- REQ-TRN-EXP-014

## References

- Uptime Institute Tier Standard: Topology
- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
