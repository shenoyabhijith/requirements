# Requirement: REQ-TRN-HA-009

## Title

Workload Restart Containment

## Requirement Statement

The data center **SHOULD** support workload restart containment such that a localized communication failure does not unnecessarily force restart of unrelated training jobs, with unrelated jobs experiencing zero interruption during single-failure events.

## Rationale

When a failure affects a set of GPU compute nodes, only training jobs with nodes in the failure domain should be impacted. If the network or job scheduler cannot distinguish between affected and unaffected jobs, a localized failure can trigger unnecessary restarts of jobs that have no dependency on the failed path. At 20,000-GPU scale with dozens of concurrent training jobs, unnecessary restarts waste hours of compute time per event. Restart containment requires clear failure domain boundaries, per-job health signaling, and isolation between job communication domains.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Restart scope | Only training jobs with nodes in the affected failure domain should be restarted |
| Unrelated job impact | Training jobs with no nodes in the failure domain SHALL experience zero interruption |
| Failure domain visibility | Network provides per-failure-domain status information to the job scheduler or orchestration platform |
| Isolation mechanism | Traffic isolation between concurrent training jobs through VRFs, VLANs, or equivalent segmentation |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that a localized failure restarts only affected training jobs; unrelated jobs experience zero interruption; failure domain status is available to the orchestration platform; traffic isolation between concurrent jobs is implemented.
2. **Partial Compliance:** Restart containment is implemented but failure domain status is not exported to the orchestrator, or traffic isolation between jobs is not fully verified.
3. **Non-Compliance:** A localized failure causes restart of training jobs with no nodes in the failure domain, or no mechanism exists to contain restarts.

## Dependencies

- REQ-TRN-HA-005
- REQ-TRN-HA-008

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/high-availability-convergence.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
