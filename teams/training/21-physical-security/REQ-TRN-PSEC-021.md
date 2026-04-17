# Requirement: REQ-TRN-PSEC-021

## Title

Auditability for Training Infrastructure Access

## Requirement Statement

The physical security system **SHALL** provide auditable access records for all racks, rows, pods, and supporting zones within training infrastructure, with the capability to generate access audit reports by zone, personnel identity, and time range within 2 hours of request.

## Rationale

Training infrastructure spans large physical footprints with many access points. When a training job fails due to suspected physical interference, operators need to quickly determine who accessed the affected racks, rows, and pods during the relevant time window. Auditable records with rapid report generation enable root-cause analysis and support compliance with security policies governing critical AI workloads.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Audit scope | Racks, rows, pods, and supporting zones (electrical, network, patching) |
| Report generation time | Within 2 hours of authorized request |
| Report filter capabilities | By zone, by personnel identity, by time range (minimum) |
| Record completeness | 100% of electronic access events captured |
| Retention | Minimum 180 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates auditable access records covering all training infrastructure zones, with report generation within 2 hours, filtering by zone/identity/time, 100% event capture, and 180-day retention.
2. **Partial Compliance:** Vendor captures access events but cannot generate filtered reports within 2 hours, or retention falls below 180 days.
3. **Non-Compliance:** Vendor cannot produce audit reports for training infrastructure access, or access events are not systematically recorded.

## Dependencies

- REQ-TRN-PSEC-012
- REQ-TRN-PSEC-016

## References

- NIST SP 800-53 Rev. 5 — PE-8 (Visitor Access Records), AU-6 (Audit Review, Analysis, and Reporting)
- TIA-942-B — Section 5.3.4 (Access Control Auditability)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
