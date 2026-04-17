# Requirement: REQ-TRN-PSEC-018

## Title

Need-Based Access to Training Cluster Infrastructure

## Requirement Statement

Access to training cluster infrastructure, including GPU compute node racks, spine and leaf switch locations, and GPU interconnect fabric patching areas, **SHALL** be limited to authorized personnel with a defined and documented operational need, and access privileges **SHALL** be reviewed at least every 30 days.

## Rationale

Training clusters run long-duration jobs where even brief physical interruptions can invalidate hours or days of computation. Limiting physical access to personnel with a documented operational need reduces the probability of accidental disruption. Frequent access reviews (every 30 days) ensure that personnel who no longer require access are promptly de-provisioned, maintaining tight control over who can physically interact with training infrastructure.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Access authorization | Documented operational need required before credential issuance |
| Access review frequency | At least every 30 days |
| De-provisioning timeline | Credentials removed within 24 hours of access revocation |
| Scope | GPU compute node racks, spine/leaf switch locations, GPU interconnect patching areas |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates documented need-based access authorization, 30-day access reviews, 24-hour de-provisioning, and coverage of all training cluster infrastructure areas.
2. **Partial Compliance:** Vendor requires authorization but reviews access less frequently than every 30 days or de-provisioning exceeds 24 hours.
3. **Non-Compliance:** Vendor has no need-based access requirement or does not conduct periodic access reviews for training infrastructure.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-016

## References

- NIST SP 800-53 Rev. 5 — PE-2 (Physical Access Authorizations), PS-5 (Personnel Transfer)
- TIA-942-B — Section 5.3.4 (Access Control)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
