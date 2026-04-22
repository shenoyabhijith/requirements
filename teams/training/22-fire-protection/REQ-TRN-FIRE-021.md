# Requirement: REQ-TRN-FIRE-021

## Title

Expansion Near Training Clusters Preserves Detection and Suppression Coverage

## Requirement Statement

Construction or expansion activity adjacent to active training clusters **SHALL NOT** degrade detection sensitivity, suppression effectiveness, or fire-rated barrier integrity in operational training zones, and any modifications to fire protection systems required by expansion work **SHALL** be completed during a planned maintenance window not exceeding 4 hours, with temporary protection measures in place during the transition.

## Rationale

Training workloads run continuously and cannot tolerate unplanned interruptions caused by construction-related degradation of fire protection. Expansion activities such as wall penetrations, HVAC modifications, or detection circuit extensions can temporarily compromise protection in adjacent live zones. Constraining modifications to planned maintenance windows with temporary protection ensures that active training clusters retain fire and life safety coverage throughout expansion phases.

## Category

- **Domain:** Fire Protection
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Detection sensitivity preservation | No reduction in detection sensitivity in operational training zones during adjacent construction |
| Suppression effectiveness | Agent concentration and hold time in operational zones unaffected by adjacent construction |
| Fire barrier integrity | Fire-rated barrier integrity maintained at all times; temporary barriers rated to match permanent construction |
| Maximum modification window | 4 hours for any fire protection system modification affecting operational training zones |
| Temporary protection | Fire watch or temporary detection deployed within 15 minutes of any fire protection impairment in operational zones |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Detection, suppression, and barrier integrity in operational training zones are unaffected by adjacent expansion; fire protection modifications are completed within 4-hour planned windows; and temporary protection is deployed within 15 minutes of any impairment.
2. **Partial Compliance:** Fire protection in operational zones is generally maintained but some modifications exceed the 4-hour window, or temporary protection deployment exceeds 15 minutes.
3. **Non-Compliance:** Adjacent construction degrades detection or suppression in operational training zones without temporary protection.

## Dependencies

- REQ-TRN-FIRE-009
- REQ-TRN-FIRE-013
- REQ-TRN-FIRE-018

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 241: Standard for Safeguarding Construction, Alteration, and Demolition Operations
- NFPA 25: Standard for the Inspection, Testing, and Maintenance of Water-Based Fire Protection Systems (Impairment chapter)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
