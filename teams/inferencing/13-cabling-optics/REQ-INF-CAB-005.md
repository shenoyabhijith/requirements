# Requirement: REQ-INF-CAB-005

## Title

Spare Cabling Capacity for New Service Nodes, GPU Blocks, and Future Network Tiers

## Requirement Statement

The cabling infrastructure **SHALL** reserve spare patch panel positions, fiber strands, and pathway capacity to accommodate the addition of new inference service nodes, GPU blocks, and at least one future network tier without requiring new pathway construction. Spare patch panel positions **SHALL** equal at least 25% of the initial active port count, and spare fiber strands **SHALL** equal at least 30% of the initial active strand count across all tiers.

## Rationale

Inference environments evolve as new service types are deployed, GPU blocks are added, and network architectures introduce additional tiers such as aggregation or edge layers. Pre-provisioned spare capacity avoids the delays and disruption of constructing new pathways and pulling new fiber in a live production environment. Without spare capacity, adding new capabilities requires extended outage windows that affect client-facing services.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare patch panel positions | 25% of initial active port count |
| Minimum spare fiber strands | 30% of initial active strand count |
| Future network tier accommodation | At least 1 additional tier without new pathway construction |
| Spare pathway capacity | Pathway fill not to exceed 60% at initial deployment |
| Spare capacity documentation | Included in as-built records |

## Compliance Criteria

1. **Full Compliance:** Vendor provides at least 25% spare patch panel positions, 30% spare fiber strands, documented capacity for one additional network tier, and pathway fill at or below 60% at initial deployment.
2. **Partial Compliance:** Vendor provides 15%-24% spare panel positions or 20%-29% spare strands, or pathway fill is between 60% and 70%.
3. **Non-Compliance:** Vendor provides less than 15% spare panel positions, less than 20% spare strands, or pathway fill exceeds 70% at initial deployment.

## Dependencies

- REQ-INF-CAB-002
- REQ-INF-CAB-012

## References

- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
