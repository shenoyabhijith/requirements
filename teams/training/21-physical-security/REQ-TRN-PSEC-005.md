# Requirement: REQ-TRN-PSEC-005

## Title

Security Zones Aligned with Operational Risk

## Requirement Statement

Physical security zones **SHALL** be defined and aligned with operational risk levels and asset criticality, with each zone assigned a documented security classification that determines access policy, monitoring intensity, and incident response priority.

## Rationale

Not all areas of an AI datacenter carry the same risk. Zones containing live GPU clusters and network interconnects require stricter controls than general office or logistics areas. Aligning security zones with operational risk ensures that protective resources are concentrated where disruption would have the greatest impact on workload availability and data integrity.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum number of risk-based security classifications | 3 (e.g., General, Restricted, Highly Restricted) |
| Zone classification documentation | Required for 100% of defined zones |
| Access policy per classification | Documented and enforced electronically |
| Classification review frequency | At least annually |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates at least three documented security classifications with corresponding access policies and monitoring levels, applied to all zones, reviewed annually.
2. **Partial Compliance:** Vendor defines security classifications but does not apply them consistently across all zones or lacks documented review frequency.
3. **Non-Compliance:** Vendor has no risk-based zone classification or applies a single policy uniformly regardless of asset criticality.

## Dependencies

- REQ-TRN-PSEC-001
- REQ-TRN-PSEC-003

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), RA-3 (Risk Assessment)
- TIA-942-B — Section 5.3 (Security Zones)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
