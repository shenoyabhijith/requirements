# Requirement: REQ-TRN-MAINT-012

## Title

Inspection and Test Access for Critical Systems

## Requirement Statement

Critical systems including power distribution, cooling, fire suppression, and monitoring **SHALL** support inspection and test access at designated test points, with a minimum of one test point per distribution path and all test points accessible without de-energizing the system under test.

## Rationale

Periodic inspection and testing of critical systems is essential for maintaining reliability in a 20,000-GPU facility. If test points are absent or require system de-energization, inspections become disruptive maintenance events rather than routine checks. Accessible test points enable predictive maintenance and early fault detection without impacting active workloads.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum test points | One per distribution path for each critical system |
| Access condition | Accessible without de-energizing the system under test |
| Systems covered | Power distribution, cooling, fire suppression, monitoring |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All critical systems have at least one test point per distribution path, and all test points are accessible without system de-energization, verified during commissioning.
2. **Partial Compliance:** Test points exist for most critical systems but some distribution paths lack test points or require de-energization for access.
3. **Non-Compliance:** Critical systems lack designated test points, or test access requires full system de-energization.

## Dependencies

- REQ-TRN-MAINT-005

## References

- NFPA 70B Recommended Practice for Electrical Equipment Maintenance
- IEEE 3007.2 Recommended Practice for Maintenance of Industrial and Commercial Power Systems

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
