# Requirement: REQ-TRN-MAINT-005

## Title

Identification and Documentation of Isolation and Shutoff Points

## Requirement Statement

All isolation points, shutoff points, and maintenance boundaries **SHALL** be clearly identified with permanent labels and **SHALL** be documented in facility maintenance drawings, with 100% coverage of all serviceable systems verified during commissioning.

## Rationale

During maintenance events in a large-scale GPU facility, technicians must quickly and accurately identify which systems can be isolated without affecting adjacent workloads. Missing or unclear isolation point identification increases the risk of unintended outages, extends repair times, and can compromise safety during lockout/tagout procedures.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Labeling coverage | 100% of isolation points, shutoff points, and maintenance boundaries |
| Label durability | Permanent labels resistant to environmental conditions for minimum 10 years |
| Documentation format | Facility maintenance drawings with indexed isolation points |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All isolation points, shutoff points, and maintenance boundaries are permanently labeled and documented in facility maintenance drawings, with 100% coverage verified during commissioning walkthrough.
2. **Partial Compliance:** Most isolation points are labeled and documented, but coverage gaps exist or labeling does not meet durability requirements.
3. **Non-Compliance:** Isolation points are not systematically labeled, or facility maintenance drawings do not include isolation point documentation.

## Dependencies

- REQ-TRN-MAINT-006

## References

- NFPA 70E Standard for Electrical Safety in the Workplace
- OSHA 29 CFR 1910.147 Control of Hazardous Energy (Lockout/Tagout)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
