# Requirement: REQ-TRN-FIRE-008

## Title

Egress Routes Maintained for All Occupied Spaces Including During Construction and Expansion

## Requirement Statement

The facility design **SHALL** provide code-compliant egress routes for all occupied spaces per IBC Chapter 10, and egress paths **SHALL** remain clear, illuminated, and accessible during all phases of construction, expansion, and normal operation, with a maximum travel distance not exceeding 250 feet from any occupied point to an exit in non-sprinklered areas or 300 feet in sprinklered areas.

## Rationale

Large-scale GPU datacenters undergo phased construction and expansion while portions of the facility remain occupied and operational. Maintaining egress routes during all phases protects personnel safety and ensures regulatory compliance. Obstructed or non-compliant egress paths during construction create life safety hazards that can result in regulatory action, project delays, and liability exposure.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum travel distance (non-sprinklered) | 250 feet per IBC Table 1017.2 |
| Maximum travel distance (sprinklered) | 300 feet per IBC Table 1017.2 |
| Emergency lighting | Minimum 1 foot-candle at floor level along egress paths, with 90-minute battery backup |
| Exit signage | Illuminated exit signs visible from a minimum of 100 feet along all egress paths |
| Construction-phase egress | Temporary egress plans maintained and updated for each construction phase, reviewed by the Authority Having Jurisdiction (AHJ) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Egress routes comply with IBC Chapter 10 travel distance limits; emergency lighting and exit signage meet specified thresholds; and documented egress plans exist for each construction phase with AHJ review.
2. **Partial Compliance:** Egress routes exist but exceed travel distance limits in some areas, or construction-phase egress plans are not formally documented.
3. **Non-Compliance:** Egress routes are obstructed, not illuminated, or not maintained during construction phases.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-009

## References

- International Building Code (IBC), Chapter 10 (Means of Egress)
- NFPA 101: Life Safety Code
- NFPA 75: Standard for the Fire Protection of Information Technology Equipment

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
