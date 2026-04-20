# Requirement: REQ-TRN-MAINT-020

## Title

Maintenance Procedures Account for Interrupted Distributed Job Costs

## Requirement Statement

Maintenance procedures for training infrastructure **SHALL** account for the operational cost of interrupted distributed jobs by including estimated GPU-hour impact for each maintenance activity and prioritizing maintenance scheduling to minimize aggregate GPU-hour loss, targeting no more than 0.1% of monthly GPU-hours lost to planned maintenance.

## Rationale

Distributed training jobs consume thousands of GPU-hours per run. Interrupting a training job forces a checkpoint rollback and restart, wasting the GPU-hours consumed since the last checkpoint. Maintenance procedures that account for these costs enable scheduling decisions that minimize aggregate GPU-hour loss and protect training throughput.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum planned maintenance GPU-hour loss | 0.1% of monthly GPU-hours |
| Impact estimation | GPU-hour impact estimated per maintenance activity |
| Scheduling optimization | Maintenance scheduled to minimize aggregate GPU-hour loss |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Maintenance procedures include GPU-hour impact estimates for each activity, maintenance scheduling optimizes for minimum aggregate GPU-hour loss, and planned maintenance does not exceed 0.1% of monthly GPU-hours.
2. **Partial Compliance:** GPU-hour impact is estimated for most activities but scheduling optimization is informal or planned maintenance loss slightly exceeds 0.1%.
3. **Non-Compliance:** Maintenance procedures do not estimate GPU-hour impact, or planned maintenance is scheduled without regard to training job costs.

## Dependencies

- REQ-TRN-MAINT-006
- REQ-TRN-MAINT-009

## References

- ISO 22237-1 Information Technology (Data Centre Facilities and Infrastructures)
- Uptime Institute Tier Standard: Operational Sustainability

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
