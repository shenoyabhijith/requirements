# Requirement: REQ-TRN-PSEC-012

## Title

Auditable Door Controls and Badge Systems

## Requirement Statement

All door controls and badge-based access systems **SHALL** generate timestamped, tamper-resistant access logs that record the identity of the credential holder, door location, access direction (entry or exit), and result (granted or denied), and **SHALL** retain these logs for a minimum of 180 days to support auditability and incident investigation.

## Rationale

Auditable access records are essential for investigating security incidents, verifying compliance with access policies, and reconstructing personnel movements in facilities housing critical AI infrastructure. Without comprehensive, tamper-resistant logs, operators cannot determine who accessed specific areas during incidents affecting GPU clusters or network equipment, and compliance audits cannot be completed effectively.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Log fields per event | Credential identity, door ID, timestamp, direction (entry/exit), result (granted/denied) |
| Log retention | Minimum 180 days |
| Log integrity | Tamper-resistant or tamper-evident with cryptographic protection |
| Log availability | Searchable and retrievable within 1 hour of authorized request |
| Coverage | 100% of electronically controlled doors |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that all electronically controlled doors generate logs with all required fields, logs are tamper-resistant, retained for at least 180 days, and retrievable within 1 hour.
2. **Partial Compliance:** Vendor logs access events but omits some required fields, retains logs for fewer than 180 days, or lacks tamper protection.
3. **Non-Compliance:** Vendor does not generate electronic access logs, or logs are not retained or searchable.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-006

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-8 (Visitor Access Records), AU-11 (Audit Record Retention)
- TIA-942-B — Section 5.3.4 (Access Control)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
