# Requirement: REQ-TRN-CAB-024

## Title

Fiber Strand Count and Pathway Capacity for 20,000 to 30,000 GPU Expansion

## Requirement Statement

The structured cabling infrastructure **SHALL** provision fiber strand counts and pathway capacity sufficient to support expansion from 20,000 GPUs to a minimum of 30,000 GPUs without requiring new pathway construction or backbone fiber re-pulls. Pathway fill ratio **SHALL NOT** exceed 60% of rated capacity at the initial 20,000-GPU deployment, and backbone fiber trunk cables **SHALL** include a minimum of 40% spare strands beyond the 20,000-GPU active requirement.

## Rationale

GPU cluster expansions in training environments require additional leaf switches, spine uplinks, and inter-pod links. If pathways and fiber trunks are filled to capacity at initial deployment, expansion requires disruptive civil works and fiber re-pulls through occupied cable trays. Maintaining pathway and strand headroom ensures GPU additions proceed with minimal disruption to running training jobs.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU deployment | 20,000 GPUs |
| Target expansion capacity | 30,000 GPUs minimum |
| Maximum pathway fill at initial deployment | 60% of rated pathway capacity |
| Minimum spare backbone fiber strands | 40% above 20,000-GPU active strand count |
| Minimum spare conduit or tray capacity | 40% above initial deployment fill |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates fiber strand counts and pathway capacity that support 30,000 GPUs, with initial pathway fill at or below 60% and spare backbone strands at or above 40% of the active count.
2. **Partial Compliance:** Vendor supports expansion to 30,000 GPUs but pathway fill exceeds 60% in select areas, or spare strand count is between 25% and 40%.
3. **Non-Compliance:** Vendor's design fills pathways above 75% at initial deployment, provides less than 25% spare strands, or requires new pathway construction to reach 30,000 GPUs.

## Dependencies

- REQ-TRN-CAB-023
- REQ-TRN-CAB-032

## References

- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
