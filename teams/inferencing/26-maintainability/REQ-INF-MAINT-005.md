# Requirement: REQ-INF-MAINT-005

## Title

Maintenance Procedures Prioritizing Live Service Continuity

## Requirement Statement

Maintenance procedures for inference infrastructure **SHALL** prioritize continuity of live user-facing services by requiring that all planned maintenance activities include a service impact assessment, a rollback plan executable within 15 minutes, and verification that redundant capacity absorbs the maintenance load before work begins.

## Rationale

Inference services handle real-time user requests that cannot be deferred or replayed. Maintenance procedures that do not prioritize live service continuity risk causing user-visible outages or latency spikes. Requiring impact assessments, rollback plans, and redundancy verification before maintenance begins ensures that live services are protected throughout the maintenance window.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Service impact assessment | Required for all planned maintenance activities |
| Rollback plan execution time | 15 minutes or less |
| Redundancy verification | Confirmed before maintenance work begins |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All planned maintenance procedures include service impact assessments, rollback plans executable within 15 minutes, and pre-maintenance redundancy verification, with documented evidence for each maintenance event.
2. **Partial Compliance:** Most maintenance procedures include required elements but specific activities lack impact assessments, rollback plans, or redundancy verification.
3. **Non-Compliance:** Maintenance procedures do not include service impact assessments, rollback plans, or redundancy verification.

## Dependencies

- REQ-INF-MAINT-001
- REQ-INF-MAINT-002

## References

- Uptime Institute Tier Standard: Operational Sustainability
- ISO 22237-1 Information Technology (Data Centre Facilities and Infrastructures)

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
