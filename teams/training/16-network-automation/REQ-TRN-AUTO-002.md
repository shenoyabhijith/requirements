# Requirement: REQ-TRN-AUTO-002

## Title

Job-Aware Change Blocking During Active Training Jobs

## Requirement Statement

The network automation platform **SHALL** query the job scheduler (for example Slurm or Kubernetes) before every change deployment and reject any change targeting switches that carry active long-running training jobs within 10 seconds of the change request, unless the change is explicitly overridden with a recorded operator approval.

## Rationale

A fabric configuration change during an active all-reduce or pipeline-parallel step can stall a 20,000-GPU training job for hours or force a restart from the last checkpoint, destroying days of compute. Making the automation platform job-aware turns the scheduler state into an authoritative safety interlock so that routine changes cannot disrupt production training jobs by accident, while still allowing explicit overrides for emergency fixes that require a recorded approval. A 10-second rejection latency is fast enough that job-aware blocking does not slow the change pipeline to an impractical pace.

## Category

- **Domain:** Network Automation
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Integration target | Job scheduler API (Slurm, Kubernetes, or equivalent) |
| Blocking latency | 10 seconds or less from change request to rejection decision |
| Override mechanism | Recorded operator approval; silent overrides are non-compliant |
| Scope of awareness | All switches carrying traffic for an active training job |
| Default policy | Reject changes targeting busy switches unless explicitly overridden |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates an automation platform that queries the job scheduler on every change request and rejects changes targeting switches carrying active jobs within 10 seconds, with operator overrides recorded in an auditable log.
2. **Partial Compliance:** Vendor provides scheduler integration but blocking latency exceeds 10 seconds, overrides are not auditable, or scheduler integration is optional rather than default-enabled.
3. **Non-Compliance:** Vendor has no job-awareness; the automation platform will deploy changes to switches carrying active training jobs without warning.

## Dependencies

- REQ-TRN-AUTO-001

## References

- RFC 6241 (NETCONF)
- OpenConfig gNMI Specification
- `research/topics/network-automation-intent.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
