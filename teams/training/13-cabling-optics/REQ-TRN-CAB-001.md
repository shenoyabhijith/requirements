# Requirement: REQ-TRN-CAB-001

## Title

Approved Media and Reach Classes for Training Fabric Links

## Requirement Statement

The training network infrastructure **SHALL** standardize approved link media and reach classes such that passive copper links do not exceed 3 meters, active electrical cable links do not exceed 7 meters, multimode optical links do not exceed 100 meters, intra-pod single-mode optical links support at least 500 meters, and inter-pod single-mode optical links support at least 2 kilometers.

## Rationale

Training fabrics operate with dense, repeatable high-speed link patterns that become difficult to scale when media selection is left to project-by-project judgment. Standard reach classes improve deployment consistency, reduce sparing complexity, and help preserve predictable job completion time by avoiding ad hoc physical-layer compromises.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Passive copper reach | 3 meters maximum |
| Active electrical cable reach | 7 meters maximum |
| Multimode optical reach | 100 meters maximum |
| Intra-pod single-mode reach | 500 meters minimum |
| Inter-pod single-mode reach | 2 kilometers minimum |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a tier-by-tier media plan meeting all stated reach limits and minimums, with approved transceiver and cable types mapped to each training link class.
2. **Partial Compliance:** Vendor defines approved media classes for most link tiers but leaves one or more required reach ranges undefined or requires unsupported exceptions for production deployment.
3. **Non-Compliance:** Vendor does not provide standardized reach classes, or proposed media types cannot satisfy the required reach limits for training deployment tiers.

## Dependencies

- None

## References

- IEEE 802.3df-2024
- TIA-568
- `research/topics/800g-optics-cabling.md`

---

*Author: Karthik*  
*Team: Training*  
*Date Created: 2026-04-24*  
*Last Updated: 2026-04-24*  
*Status: Draft*
