# Requirement: REQ-TRN-PSEC-010

## Title

Surveillance Data Retention

## Requirement Statement

All surveillance recordings **SHALL** be retained for a minimum of 90 days in accordance with the facility security policy, stored on tamper-resistant media, and accessible for authorized review within 4 hours of a retrieval request.

## Rationale

Security incidents, access policy violations, and equipment tampering may not be discovered immediately. A 90-day minimum retention window ensures that forensic evidence remains available for investigation even when incidents are identified after a delay. Tamper-resistant storage protects the evidentiary value of recordings, and timely retrieval supports rapid incident response in environments supporting critical AI workloads.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum retention period | 90 days |
| Storage integrity | Tamper-resistant or tamper-evident media with access logging |
| Retrieval time | Accessible within 4 hours of authorized request |
| Storage capacity planning | Sized for 100% of cameras at continuous recording for retention period |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 90-day or greater retention for all surveillance recordings on tamper-resistant storage, with documented retrieval capability within 4 hours and storage capacity sized for full continuous recording.
2. **Partial Compliance:** Vendor retains recordings for at least 90 days but lacks tamper-resistant storage, or retrieval exceeds 4 hours.
3. **Non-Compliance:** Vendor retains recordings for fewer than 90 days, has no tamper protection, or cannot retrieve recordings in a timely manner.

## Dependencies

- REQ-TRN-PSEC-009

## References

- NIST SP 800-53 Rev. 5 (PE-6 (Monitoring Physical Access), AU-11 (Audit Record Retention))
- TIA-942-B (Section 5.3.5 (Video Surveillance))

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
