# Requirement: REQ-TRN-MAINT-006

## Title

Maintenance Execution Using Approved Procedures and Controlled States

## Requirement Statement

All maintenance activities **SHALL** be executable using approved written procedures and controlled operating states, with each procedure reviewed and approved at least annually and available at the point of work within 2 minutes.

## Rationale

A 20,000-GPU facility involves complex interdependencies among power, cooling, network, and compute systems. Uncontrolled or ad-hoc maintenance introduces risk of cascading failures, safety incidents, and extended outages. Approved procedures and controlled operating states ensure repeatable, safe maintenance execution that protects both personnel and workload availability.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Procedure availability | Accessible at point of work within 2 minutes |
| Review cycle | At least annually for all maintenance procedures |
| Controlled states | Defined for each maintenance scenario with entry and exit criteria |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All maintenance activities have approved written procedures with defined controlled operating states, procedures are reviewed at least annually, and are accessible at the point of work within 2 minutes.
2. **Partial Compliance:** Procedures exist for most maintenance activities but some lack annual review, controlled state definitions, or point-of-work accessibility.
3. **Non-Compliance:** Maintenance activities are performed without approved written procedures, or controlled operating states are not defined.

## Dependencies

- REQ-TRN-MAINT-005

## References

- OSHA 29 CFR 1910.147 Control of Hazardous Energy (Lockout/Tagout)
- NFPA 70E Standard for Electrical Safety in the Workplace

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
