# Requirement: REQ-TRN-MAINT-016

## Title

Training Infrastructure Serviceability Without Interruption to Unrelated Pods

## Requirement Statement

Training infrastructure **SHALL** be serviceable without causing unnecessary interruption to unrelated training pods, with maintenance on any single pod completing within 2 hours and producing zero measurable impact on jobs running in other pods.

## Rationale

Distributed training jobs span hundreds or thousands of GPUs within a pod. If maintenance on one pod disrupts collective operations in an unrelated pod, job completion times increase across the facility. Isolating maintenance impact to the affected pod preserves GPU utilization and prevents checkpoint-and-restart penalties on unrelated training workloads.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum single-pod maintenance window | 2 hours |
| Cross-pod impact | Zero measurable impact on jobs in unrelated pods |
| Isolation verification | Demonstrated during commissioning with simulated pod maintenance |

## Compliance Criteria

1. **Full Compliance:** Design demonstrates that maintenance on any single training pod completes within 2 hours and produces zero measurable impact on jobs in unrelated pods, verified during commissioning.
2. **Partial Compliance:** Pod-level maintenance isolation is achieved for most scenarios but specific maintenance activities may cause brief, documented impact to adjacent pods.
3. **Non-Compliance:** Maintenance on one training pod routinely disrupts jobs in unrelated pods, or maintenance windows exceed 2 hours.

## Dependencies

- REQ-TRN-MAINT-009
- REQ-TRN-MAINT-005

## References

- Uptime Institute Tier Standard: Topology
- ISO 22237-1 Information Technology — Data Centre Facilities and Infrastructures

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
