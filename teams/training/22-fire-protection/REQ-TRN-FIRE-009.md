# Requirement: REQ-TRN-FIRE-009

## Title

Life Safety Systems Operational During Construction, Cutover, and Expansion

## Requirement Statement

All life safety systems, including fire detection, alarm notification, emergency lighting, and egress provisions, **SHALL** remain operational in all occupied and energized areas during construction, equipment cutover, and facility expansion phases, and any temporary impairment of life safety systems **SHALL NOT** exceed 4 hours without an approved fire watch and an impairment management plan filed with the Authority Having Jurisdiction (AHJ).

## Rationale

Phased datacenter construction creates periods where construction activity and live operations coexist. Interruptions to life safety systems during these periods expose personnel and equipment to unacceptable risk. Limiting impairment duration and requiring formal fire watch procedures ensures that protection gaps are minimized and managed during transitions.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum impairment duration without fire watch | 0 hours (fire watch required for any impairment in occupied/energized areas) |
| Maximum impairment duration with fire watch | 4 hours; beyond 4 hours requires AHJ-approved impairment management plan |
| Fire watch staffing | Minimum 1 trained fire watch per 10,000 square feet of impaired area |
| Impairment notification | Building management and fire department notified within 15 minutes of any life safety system impairment |
| System restoration verification | Functional test of restored systems within 1 hour of impairment end |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Life safety systems remain operational in all occupied areas during construction and expansion; impairment management procedures are documented and filed with the AHJ; fire watch is deployed for any impairment; and system restoration is verified by functional test.
2. **Partial Compliance:** Impairment management procedures exist but fire watch response times or impairment notification times exceed specified thresholds.
3. **Non-Compliance:** Life safety systems are disabled during construction without fire watch or impairment management plan.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-008

## References

- NFPA 25: Standard for the Inspection, Testing, and Maintenance of Water-Based Fire Protection Systems (Impairment chapter)
- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 101: Life Safety Code
- International Building Code (IBC)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
