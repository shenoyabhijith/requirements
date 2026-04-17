# Requirement: REQ-INF-PSEC-002

## Title

Inference Zone Segmentation for Minimum Access Scope

## Requirement Statement

Inferencing infrastructure **SHALL** be segmented into physical security zones scoped to the smallest practical area, such that unauthorized access to one zone does not grant physical access to adjacent inferencing zones, and no single zone **SHALL** contain more than 25% of total inferencing GPU capacity.

## Rationale

Segmenting inferencing infrastructure into small security zones limits the blast radius of a physical security breach. If an unauthorized individual gains access to one zone, the impact is contained to a fraction of total inferencing capacity rather than the entire deployment. Capping each zone at 25% of total GPU capacity ensures that a single breach cannot compromise more than one quarter of inferencing service capacity.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum GPU capacity per zone | 25% of total inferencing GPU capacity |
| Zone isolation | Independent access control at each zone boundary |
| Cross-zone access prevention | Unauthorized access to one zone **SHALL NOT** enable access to adjacent zones |
| Minimum number of zones | 4 |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates at least 4 independently controlled inferencing zones, each containing no more than 25% of total inferencing GPU capacity, with no cross-zone access paths.
2. **Partial Compliance:** Vendor segments inferencing infrastructure but exceeds the 25% threshold per zone or has shared access paths between zones.
3. **Non-Compliance:** Vendor places all inferencing infrastructure in a single security zone with no segmentation.

## Dependencies

- REQ-INF-PSEC-001

## References

- NIST SP 800-53 Rev. 5 (PE-3 (Physical Access Control), SC-32 (Information System Partitioning))
- TIA-942-B (Section 5.3 (Security Zones))

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
