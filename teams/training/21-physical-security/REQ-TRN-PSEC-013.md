# Requirement: REQ-TRN-PSEC-013

## Title

Visitor and Contractor Escort Procedures

## Requirement Statement

The facility **SHALL** enforce documented escort procedures requiring that all visitors and contractors in restricted zones be accompanied by authorized escort personnel at all times, with escort ratios not exceeding 5 visitors or contractors per escort.

## Rationale

Visitors and contractors who are unfamiliar with facility operations and security boundaries pose elevated risk in zones containing live GPU clusters, network interconnects, and power distribution systems. Mandatory escort procedures reduce the risk of accidental equipment disruption, unauthorized access to sensitive areas, and policy violations. A defined escort ratio ensures that escorts can effectively monitor the personnel they accompany.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Escort requirement | Mandatory for all visitors and contractors in restricted zones |
| Maximum escort ratio | 5 escorted persons per 1 authorized escort |
| Escort documentation | Sign-in/sign-out with timestamp, escort identity, and zones visited |
| Escort qualification | Escort personnel **SHALL** hold access credentials for all zones visited |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates documented escort procedures with mandatory accompaniment in restricted zones, escort ratios of 5:1 or better, complete sign-in/sign-out records, and qualified escort personnel.
2. **Partial Compliance:** Vendor has escort procedures but does not enforce a maximum ratio, lacks documentation, or allows unescorted access in some restricted zones.
3. **Non-Compliance:** Vendor has no escort procedures or allows visitors and contractors to move unescorted through restricted zones.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-006

## References

- NIST SP 800-53 Rev. 5 (PE-7 (Visitor Control), PE-8 (Visitor Access Records))
- TIA-942-B (Section 5.3.4 (Access Control))

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
