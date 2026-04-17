# Requirement: REQ-INF-PSEC-006

## Title

Separation of Inference Access Paths from Non-Production Personnel

## Requirement Statement

Physical access paths to live inferencing infrastructure **SHALL** be designed so that non-production personnel (contractors, visitors, delivery personnel) cannot traverse or observe inferencing zones, and **SHALL NOT** share corridors, doors, or access control points between production inferencing zones and non-production areas.

## Rationale

Shared access paths between inferencing production zones and non-production areas create opportunities for unauthorized observation, tailgating, or accidental entry into zones serving live user traffic. Physically separating access paths eliminates these risks and ensures that only authorized operations personnel with valid credentials can approach inferencing equipment, protecting service continuity and data confidentiality.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Path separation | No shared corridors, doors, or access control points between inferencing and non-production zones |
| Visual isolation | Inferencing zones not observable from non-production access paths |
| Access point independence | Dedicated entry and exit points for inferencing zones |
| Non-production personnel categories | Contractors, visitors, delivery personnel |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates physically separate access paths for inferencing zones with no shared corridors, doors, or access control points with non-production areas, and visual isolation preventing observation from non-production paths.
2. **Partial Compliance:** Vendor provides separate access points but shares some corridors or lacks visual isolation.
3. **Non-Compliance:** Vendor routes non-production personnel through or past live inferencing zones.

## Dependencies

- REQ-INF-PSEC-002

## References

- NIST SP 800-53 Rev. 5 (PE-3 (Physical Access Control), PE-18 (Location of Information System Components))
- TIA-942-B (Section 5.3.3 (Traffic Flow and Access Path Design))

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
