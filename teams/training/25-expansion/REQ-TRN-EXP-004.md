# Requirement: REQ-TRN-EXP-004

## Title

Expansion Work Sequenced to Minimize Risk to Active Production

## Requirement Statement

All expansion work **SHALL** be sequenced and scheduled to minimize risk to active production workloads, and **SHALL NOT** require a full facility shutdown at any point during the expansion process.

## Rationale

GPU compute facilities supporting inferencing and training workloads must maintain continuous availability. Expansion activities that are not carefully sequenced can introduce power transients, cooling disruptions, or accidental pathway disturbance that degrades or halts production jobs. Sequencing expansion work to avoid full shutdowns protects GPU utilization and job completion timelines.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Full facility shutdown | Not permitted during any expansion phase |
| Production impact window | Planned production impact **SHALL NOT** exceed 4 hours per individual maintenance event |
| Risk assessment | Written risk assessment required for each expansion activity that occurs within 15 meters of live production equipment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a phased work sequence that avoids any full facility shutdown, limits individual production impact events to 4 hours or less, and includes written risk assessments for work near live production equipment.
2. **Partial Compliance:** Vendor avoids full facility shutdowns but cannot limit individual production impact events to 4 hours, or does not provide risk assessments for all work near live equipment.
3. **Non-Compliance:** Vendor expansion plan requires one or more full facility shutdowns, or does not address production impact sequencing.

## Dependencies

- REQ-TRN-EXP-001
- REQ-TRN-EXP-008

## References

- NFPA 70E — Standard for Electrical Safety in the Workplace
- Uptime Institute Tier Standard: Operational Sustainability

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
