# Requirement: REQ-INF-EXP-003

## Title

Construction and Cutover Planned to Minimize Service Interruption Risk

## Requirement Statement

All construction and cutover activities associated with inference expansion **SHALL** be planned with documented risk assessments, scheduled during lowest-traffic periods where feasible, and executed under a controlled change-management process that includes rollback procedures executable within 15 minutes.

## Rationale

Inference services handle user-facing traffic with contractual availability commitments. Construction and cutover activities near live inference infrastructure carry inherent risk of accidental service interruption. Planning these activities during low-traffic periods, assessing risks in advance, and maintaining rapid rollback capability minimize the probability and duration of any service impact.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Risk assessment | Written risk assessment required for each construction or cutover activity within 20 meters of live inference infrastructure |
| Scheduling preference | Cutover activities **SHOULD** be scheduled during periods of lowest traffic volume as determined by historical traffic analysis |
| Rollback capability | Rollback procedures **SHALL** be executable within 15 minutes of a decision to abort |
| Change-management gate | All cutover activities require change-management approval before execution |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates documented risk assessments for all work near live inference infrastructure, preferential scheduling during low-traffic periods, rollback procedures executable within 15 minutes, and mandatory change-management approval.
2. **Partial Compliance:** Vendor has risk assessments and change management but cannot guarantee 15-minute rollback, or does not schedule work based on traffic patterns.
3. **Non-Compliance:** Vendor has no risk assessment or change-management process for construction and cutover near live inference infrastructure.

## Dependencies

- REQ-INF-EXP-001

## References

- ITIL 4 — Change Enablement Practice
- Uptime Institute Tier Standard: Operational Sustainability

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
