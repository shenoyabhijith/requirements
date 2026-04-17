# Requirement: REQ-TRN-CAB-018

## Title

Redundant Pathways with Physical Diversity Where Required

## Requirement Statement

The cabling infrastructure **SHALL** provide physically diverse redundant pathways for all backbone and spine-tier links, with redundant paths routed through separate cable trays, conduits, or rooms such that no single physical event (fire, water intrusion, or mechanical damage) can disable both the primary and redundant path simultaneously.

## Rationale

Large-scale training jobs span thousands of GPUs and depend on continuous backbone connectivity. A single physical event that disables both primary and redundant backbone paths would isolate entire sections of the GPU fabric, causing catastrophic job failures and extended recovery times. Physical diversity in pathway routing ensures that redundancy is genuine and survives localized physical incidents.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Pathway diversity requirement | Primary and redundant paths in separate trays, conduits, or rooms |
| Minimum physical separation | Separate fire zones or minimum 3 m separation where separate rooms are not feasible |
| Scope of diversity requirement | All backbone and spine-tier links |
| Single-event survivability | No single localized event disables both paths |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides physically diverse redundant pathways for all backbone and spine-tier links, with primary and redundant paths routed through separate fire zones or maintaining at least 3 m separation, and documents single-event survivability for all redundant path pairs.
2. **Partial Compliance:** Vendor provides diverse pathways for most backbone links but some spine-tier links share a common pathway segment, or separation is less than 3 m in constrained areas with documented mitigation.
3. **Non-Compliance:** Vendor does not provide physically diverse pathways for backbone links, or primary and redundant paths share common trays or conduits with no diversity.

## Dependencies

- REQ-TRN-CAB-006
- REQ-TRN-CAB-019

## References

- TIA-942 Telecommunications Infrastructure Standard for Data Centers
- TIA-569 Telecommunications Pathways and Spaces
- NFPA 75 Standard for the Fire Protection of Information Technology Equipment

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
