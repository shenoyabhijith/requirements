# Requirement: REQ-INF-CAB-002

## Title

Modular Horizontal Cabling Scale-Out from 20,000 to 30,000 GPUs

## Requirement Statement

The cabling infrastructure **SHALL** support modular horizontal scale-out from 20,000 to a minimum of 30,000 inference GPUs by adding pre-defined cabling modules without requiring re-architecture of the existing cable plant. Each cabling module **SHALL** connect a minimum of 512 GPU compute nodes using a standardized bill of materials, and the overall pathway capacity **SHALL NOT** exceed 60% fill at the 20,000-GPU deployment.

## Rationale

Inference capacity must scale to meet growing request volume without redesigning the physical plant. A modular cabling approach with standardized modules and pre-planned pathway capacity allows incremental expansion that preserves service continuity for existing inference workloads. Without modular planning, each expansion becomes a custom project that delays GPU activation and risks disruption to production services.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU deployment | 20,000 GPUs |
| Target expansion capacity | 30,000 GPUs minimum |
| Minimum GPU compute nodes per cabling module | 512 nodes |
| Maximum pathway fill at initial deployment | 60% of rated pathway capacity |
| Module standardization | Identical BOM per cabling module |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a modular cabling design supporting scale from 20,000 to 30,000 GPUs with standardized modules of at least 512 nodes each, pathway fill at or below 60% at initial deployment, and no re-architecture required.
2. **Partial Compliance:** Vendor supports modular expansion but module size varies, or pathway fill is between 60% and 70% at initial deployment.
3. **Non-Compliance:** Vendor's cabling design does not support modular expansion, requires re-architecture to scale beyond 20,000 GPUs, or pathway fill exceeds 70% at initial deployment.

## Dependencies

- REQ-INF-CAB-005
- REQ-INF-CAB-011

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
