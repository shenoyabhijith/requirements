# Requirement: REQ-TRN-COMM-013

## Title

Operations Personnel Training Before Turnover

## Requirement Statement

Operations personnel **SHALL** complete training on all commissioned infrastructure subsystems before turnover to production, with training covering normal operations, alarm response, emergency procedures, and preventive maintenance for at least 90% of assigned staff.

## Rationale

Commissioned infrastructure is only as reliable as the team that operates it. Untrained operators responding to alarms, failures, or maintenance events in a high-density GPU environment can make errors that cascade across fault domains. Completing training before turnover ensures that operators understand system behavior, response procedures, and maintenance requirements from the first day of production operation.

## Category

- **Domain:** Commissioning
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Training completion gate | Before turnover to production |
| Staff coverage | At least 90% of assigned operations personnel |
| Training topics | Normal operations, alarm response, emergency procedures, preventive maintenance |
| Documentation | Training records maintained with names, dates, topics, and completion status |
| Competency verification | Demonstrated competency assessment for each training topic |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a training program completed before turnover, covering all four topics, with documented completion by at least 90% of assigned staff and competency verification.
2. **Partial Compliance:** Vendor provides training but does not complete it before turnover, or covers fewer than all four topics, or does not meet the 90% staff coverage threshold.
3. **Non-Compliance:** Vendor does not provide operations training before turnover, or has no documented training program.

## Dependencies

- REQ-TRN-COMM-015

## References

- ASHRAE Guideline 0 (The Commissioning Process)
- NETA ATS (Acceptance Testing Specifications for Electrical Power Equipment and Systems)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
