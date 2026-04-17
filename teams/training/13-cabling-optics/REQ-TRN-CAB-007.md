# Requirement: REQ-TRN-CAB-007

## Title

Fiber and Copper Pathway Segregation per Engineering Standards

## Requirement Statement

The cabling infrastructure **SHALL** maintain physical segregation between fiber optic and copper cabling pathways in accordance with TIA-569 engineering standards, ensuring that fiber cables are not subjected to crushing loads, electromagnetic interference, or bend radius violations caused by co-routing with copper power or data cables.

## Rationale

Fiber optic cables are susceptible to signal degradation from excessive mechanical stress, while copper cables carrying power or high-speed data can generate electromagnetic interference. Segregating these media types prevents cross-contamination of failure modes and ensures that each cable type operates within its specified mechanical and environmental envelope, maintaining the link reliability required for sustained GPU training workloads.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fiber and copper pathway separation | Dedicated trays or conduits per media type |
| Minimum separation from power cables | 300 mm for unshielded data cables per TIA-569 |
| Fiber pathway load limit | Shall not exceed manufacturer-specified cable crush rating |
| EMI exposure for fiber pathways | No requirement; fiber immune, but pathway integrity maintained |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor's design provides dedicated pathways for fiber and copper media, maintains minimum separation distances from power cables per TIA-569, and documents that fiber pathways do not exceed crush load ratings.
2. **Partial Compliance:** Vendor segregates fiber and copper in most areas but allows co-routing in select constrained spaces with documented mitigation measures.
3. **Non-Compliance:** Vendor co-routes fiber and copper cables without segregation, or fiber cables share pathways with power cables without meeting minimum separation distances.

## Dependencies

- REQ-TRN-CAB-006
- REQ-TRN-CAB-013

## References

- TIA-569 Telecommunications Pathways and Spaces
- TIA-568 Structured Cabling Standard
- TIA-758 Customer-Owned Outside Plant Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
