# Requirement: REQ-TRN-CAB-008

## Title

Clear Separation of Production, Storage, Management, Security, and Out-of-Band Cabling

## Requirement Statement

The cabling infrastructure **SHALL** provide physically identifiable separation of cabling for production GPU traffic, storage networking, in-band management, security monitoring, and out-of-band management networks through the use of dedicated patch panels, color-coded cabling or labeling, and separate pathway assignments where feasible.

## Rationale

Commingled network plane cabling increases the risk of cross-connection errors, complicates troubleshooting, and makes it difficult to enforce security boundaries between management and production networks. Clear physical separation ensures that operators can quickly identify, trace, and service cables for a specific network plane without risk of disrupting unrelated traffic, which is essential in environments where training jobs depend on simultaneous operation of all network planes.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Network planes requiring separation | Production, storage, management, security, out-of-band (minimum 5) |
| Identification method | Color-coded cabling, labeling, or dedicated patch panels per plane |
| Patch panel separation | Dedicated patch panel sections or frames per network plane |
| Cross-connect restriction | No shared cross-connect fields between production and out-of-band planes |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides physically separated or clearly identified cabling for all five network planes, with dedicated patch panel sections and a documented color-coding or labeling scheme, and no shared cross-connects between production and out-of-band networks.
2. **Partial Compliance:** Vendor separates most network planes but combines two non-security planes on shared patch panels with labeling-only differentiation.
3. **Non-Compliance:** Vendor does not provide physical or visual separation between network planes, or production and out-of-band cabling share cross-connect fields.

## Dependencies

- REQ-TRN-CAB-003
- REQ-TRN-CAB-015

## References

- TIA-606 Administration Standard for Telecommunications Infrastructure
- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
