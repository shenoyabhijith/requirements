# Requirement: REQ-TRN-PSEC-014

## Title

Minimization of Shared Access to Critical Rooms

## Requirement Statement

The facility design **SHALL** minimize shared access to critical rooms by ensuring that no single credential grants access to more than 3 critical room categories (network rooms, electrical rooms, mechanical rooms, control rooms, and data halls) unless the holder has a documented operational justification approved by facility management.

## Rationale

Broad access credentials increase the blast radius of a compromised credential and create unnecessary exposure to areas where accidental or malicious actions can disrupt GPU workloads. Limiting the scope of any single credential to a small number of critical room categories enforces least-privilege principles and reduces the likelihood that a single security failure compromises multiple infrastructure domains.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum critical room categories per credential | 3, unless approved exception documented |
| Critical room categories | Network rooms, electrical rooms, mechanical rooms, control rooms, data halls |
| Exception approval authority | Facility management or designated security officer |
| Exception review frequency | At least every 90 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that no credential accesses more than 3 critical room categories without documented, management-approved exception, and exceptions are reviewed at least every 90 days.
2. **Partial Compliance:** Vendor limits credential scope but does not enforce a specific maximum or lacks an exception review process.
3. **Non-Compliance:** Vendor issues credentials with unrestricted access to all critical room categories without justification or oversight.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-005

## References

- NIST SP 800-53 Rev. 5 — AC-6 (Least Privilege), PE-2 (Physical Access Authorizations)
- TIA-942-B — Section 5.3.4 (Access Control)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
