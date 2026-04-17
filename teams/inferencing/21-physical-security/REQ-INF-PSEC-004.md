# Requirement: REQ-INF-PSEC-004

## Title

Physical Controls to Prevent Accidental Disruption

## Requirement Statement

Physical security controls **SHALL** reduce the risk of accidental disruption to live inferencing services during maintenance and expansion activities by requiring work authorization, physical barriers around active equipment, and lockout/tagout procedures for any power or network changes within 10 meters of live inferencing infrastructure.

## Rationale

Inferencing services handle real-time user requests and are sensitive to even momentary disruptions. Maintenance and expansion activities near live infrastructure introduce risks of accidental cable disconnection, power interruption, or equipment displacement. Work authorization, physical barriers, and lockout/tagout procedures create multiple safeguards that prevent maintenance activities from cascading into service outages.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Controlled proximity threshold | 10 meters from live inferencing infrastructure |
| Work authorization | Documented and approved before maintenance begins |
| Physical barriers | Required around active equipment during nearby maintenance |
| Lockout/tagout | Required for any power or network changes within threshold |
| Incident notification | Operations team notified before and after maintenance window |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates documented work authorization, physical barriers, and lockout/tagout procedures for all maintenance within 10 meters of live inferencing infrastructure, with operations team notification.
2. **Partial Compliance:** Vendor has work authorization but lacks physical barriers or lockout/tagout procedures within the threshold distance.
3. **Non-Compliance:** Vendor has no formal process for controlling maintenance activities near live inferencing infrastructure.

## Dependencies

- REQ-INF-PSEC-001
- REQ-INF-PSEC-002

## References

- NIST SP 800-53 Rev. 5 (PE-3 (Physical Access Control), MA-2 (Controlled Maintenance))
- TIA-942-B (Section 5.3 (Maintenance and Operations Controls))

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
