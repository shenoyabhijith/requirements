# Requirement: REQ-TRN-MAINT-015

## Title

Operations and Maintenance Procedures Delivered at Turnover

## Requirement Statement

Complete operations and maintenance procedures **SHALL** be delivered as part of facility turnover, covering 100% of installed systems, with each procedure validated through at least one witnessed test or walkthrough before acceptance.

## Rationale

A 20,000-GPU facility cannot achieve its availability and maintainability objectives if operations staff lack validated procedures at the time of turnover. Incomplete or untested procedures create knowledge gaps that increase mean time to repair and raise the risk of maintenance errors during the critical early operating period.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Procedure coverage | 100% of installed systems |
| Validation method | At least one witnessed test or walkthrough per procedure |
| Delivery timing | At facility turnover, before operational acceptance |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Operations and maintenance procedures covering 100% of installed systems are delivered at turnover, with documented evidence of at least one witnessed test or walkthrough per procedure.
2. **Partial Compliance:** Procedures are delivered for most systems but coverage gaps exist, or validation evidence is incomplete.
3. **Non-Compliance:** Operations and maintenance procedures are not delivered at turnover, or procedures are delivered without any validation.

## Dependencies

- REQ-TRN-MAINT-006
- REQ-TRN-MAINT-014

## References

- ASHRAE Guideline 0 The Commissioning Process
- BICSI 002 Data Center Design and Implementation Best Practices

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
