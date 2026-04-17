# Requirement: REQ-TRN-PSEC-008

## Title

Expansion Area Segregation from Active Production

## Requirement Statement

Facility areas designated for future expansion **SHALL** be physically segregated from active production zones using permanent or temporary barriers, with independent access controls that prevent construction personnel and activities from accessing live infrastructure.

## Rationale

Expansion activities introduce external contractors, construction equipment, and environmental hazards (dust, vibration, power interruptions) that can disrupt GPU workloads. Physical segregation ensures that construction work does not create unauthorized access paths to production data halls, network rooms, or electrical rooms, protecting ongoing inferencing and training operations during facility growth.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Barrier type | Permanent walls or rated temporary barriers with locking access points |
| Access control | Independent credentials for expansion zones, not valid in production zones |
| Environmental isolation | Dust and debris barriers at all expansion-to-production boundaries |
| Surveillance | Coverage of expansion zone entry and exit points |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates physical barriers between expansion and production areas, independent access controls preventing cross-zone credential use, environmental isolation measures, and surveillance at expansion zone boundaries.
2. **Partial Compliance:** Vendor provides barriers but shares credentials between expansion and production zones or lacks environmental isolation.
3. **Non-Compliance:** Vendor has no physical segregation between expansion and production areas, or expansion personnel have unrestricted access to production zones.

## Dependencies

- REQ-TRN-PSEC-002
- REQ-TRN-PSEC-003

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-18 (Location of Information System Components)
- TIA-942-B — Section 5.3 (Facility Expansion and Phasing)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
