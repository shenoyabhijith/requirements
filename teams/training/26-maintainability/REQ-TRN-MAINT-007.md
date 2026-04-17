# Requirement: REQ-TRN-MAINT-007

## Title

Service Routes for Equipment Replacement

## Requirement Statement

The facility **SHALL** maintain dedicated service routes capable of accommodating equipment weighing up to 500 kg and measuring up to 2 meters in any dimension for both production areas and planned expansion areas, with no service route obstructed by permanent installations.

## Rationale

GPU compute nodes, power distribution units, cooling equipment, and network switches require periodic replacement. If service routes are blocked, undersized, or absent in expansion areas, equipment replacement becomes slow and hazardous, extending maintenance windows and increasing the risk of collateral damage to adjacent production systems.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum equipment weight supported | 500 kg per item along service route |
| Maximum equipment dimension | 2 meters in any single dimension |
| Route availability | Production and expansion areas, no permanent obstructions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Design documents and floor plans show dedicated service routes in all production and expansion areas, rated for 500 kg loads and 2-meter equipment dimensions, with no permanent obstructions along any route.
2. **Partial Compliance:** Service routes exist for production areas but expansion areas lack defined routes, or weight/dimension ratings are below specified thresholds.
3. **Non-Compliance:** No dedicated service routes are defined, or routes are obstructed by permanent installations.

## Dependencies

- REQ-TRN-MAINT-003

## References

- BICSI 002 Data Center Design and Implementation Best Practices
- ISO 22237-3 Information Technology — Data Centre Facilities and Infrastructures

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
