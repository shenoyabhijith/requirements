# Requirement: REQ-TRN-CAB-006

## Title

Backbone and Horizontal Cable Routing to Minimize Congestion and Maintenance Risk

## Requirement Statement

The cabling design **SHALL** route backbone and horizontal cables through physically separate pathways and **SHALL** ensure that no single cable tray or conduit serves as the sole pathway for more than one fault domain, minimizing congestion and risk during maintenance activities.

## Rationale

When backbone and horizontal cables share pathways, maintenance on one tier risks damaging cables in the other, and pathway congestion makes it difficult to trace, add, or replace individual cables. Physically separate routing reduces the blast radius of maintenance errors and ensures that cable additions or removals in one tier do not affect the other, protecting training job continuity.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Backbone and horizontal pathway separation | Physically separate trays or conduits required |
| Maximum fault domains per pathway | 1 fault domain per cable tray or conduit |
| Minimum clearance between parallel pathways | 150 mm where pathways run in parallel |
| Pathway labeling | Each tray and conduit labeled with served fault domain |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor's routing design uses physically separate pathways for backbone and horizontal cabling, no pathway serves more than one fault domain, pathways maintain minimum clearance, and all pathways are labeled by fault domain.
2. **Partial Compliance:** Vendor separates backbone and horizontal cabling but some pathways serve more than one fault domain, or labeling is incomplete.
3. **Non-Compliance:** Backbone and horizontal cables share pathways, or a single pathway serves multiple fault domains with no separation or mitigation plan.

## Dependencies

- REQ-TRN-CAB-005
- REQ-TRN-CAB-017

## References

- TIA-569 Telecommunications Pathways and Spaces
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
