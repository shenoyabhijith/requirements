# Requirement: REQ-TRN-MAINT-018

## Title

Service Access Preservation During Expansion

## Requirement Statement

Service access to training power distribution, cooling systems, structured cabling, and telemetry infrastructure **SHALL** be preserved during all expansion phases, with no existing service access point obstructed or degraded by expansion construction activities for more than 24 hours.

## Rationale

Expansion from 20,000 to 30,000 GPUs involves construction activities adjacent to live production training infrastructure. If expansion work blocks service access to existing power, cooling, cabling, or telemetry systems, the facility cannot perform timely maintenance on production systems, increasing risk to active training jobs and degrading overall availability.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum access point obstruction duration | 24 hours during expansion construction |
| Systems protected | Power distribution, cooling, structured cabling, telemetry |
| Expansion scope | All planned expansion phases from 20,000 to 30,000 GPUs |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Expansion plans demonstrate that no existing service access point is obstructed for more than 24 hours, with temporary alternative access documented for any period of obstruction.
2. **Partial Compliance:** Most service access points are preserved during expansion but specific points are obstructed for more than 24 hours with documented mitigation plans.
3. **Non-Compliance:** Expansion plans do not address service access preservation, or multiple access points are obstructed indefinitely during construction.

## Dependencies

- REQ-TRN-MAINT-002
- REQ-TRN-MAINT-004

## References

- BICSI 002 Data Center Design and Implementation Best Practices
- ISO 22237-3 Information Technology (Data Centre Facilities and Infrastructures)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
