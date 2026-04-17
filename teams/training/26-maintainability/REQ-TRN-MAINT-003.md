# Requirement: REQ-TRN-MAINT-003

## Title

Minimum Equipment Clearance for Maintenance Access

## Requirement Statement

Equipment placement **SHALL** provide a minimum clearance of 1 meter on all serviceable sides to enable safe inspection, maintenance, repair, and replacement of components without obstruction.

## Rationale

Dense GPU compute environments pack substantial power, cooling, and networking equipment into limited floor space. Insufficient clearance around equipment prevents technicians from safely performing inspections and repairs, increases mean time to repair, and raises the risk of accidental damage to adjacent systems during maintenance activities.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum clearance on serviceable sides | 1 meter (1,000 mm) |
| Clearance measurement reference | From outermost surface of installed equipment to nearest obstruction |
| Applicability | All equipment requiring periodic inspection, maintenance, or replacement |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Floor plans and elevation drawings confirm a minimum of 1 meter clearance on all serviceable sides of every maintainable equipment item, verified during design review and commissioning.
2. **Partial Compliance:** Most equipment meets the 1-meter clearance requirement, but specific locations have documented exceptions with alternative access provisions.
3. **Non-Compliance:** Equipment clearances are below 1 meter on serviceable sides with no documented alternative access provisions.

## Dependencies

- None

## References

- NFPA 70 National Electrical Code, Article 110.26 (working space requirements)
- BICSI 002 Data Center Design and Implementation Best Practices

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
