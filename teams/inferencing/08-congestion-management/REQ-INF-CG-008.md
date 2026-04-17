# Requirement: REQ-INF-CG-008

## Title

Queue Management to Protect Critical Inference Classes

## Requirement Statement

Queue management policies **SHALL** be configured to reduce excessive queue buildup and protect critical inference classes, with ECN marking or active queue management applied to inference queues before queue depth reaches 70% of allocated buffer.

## Rationale

Excessive queue buildup adds latency to every packet that traverses the congested port — even packets that arrive after the congestion has cleared must wait behind the accumulated queue. For inference traffic where P99 latency is the critical metric, allowing queues to fill completely before taking action is unacceptable. Early congestion signaling through ECN or active queue management (WRED) begins reducing sending rates before queues are full, keeping queuing latency bounded and preventing the tail-latency spikes that result from full-buffer situations.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| ECN marking trigger | ECN marking begins before queue depth reaches 70% of allocated buffer |
| Queue depth monitoring | Per-queue depth monitored and exported at 1-second intervals or less |
| Active queue management | WRED or equivalent applied to lossy traffic classes to prevent tail-drop |
| Inference queue protection | Inference traffic class queue SHALL NOT reach 100% depth under normal operating conditions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** ECN marking activates before 70% queue depth on inference queues; per-queue depth is monitored at 1-second intervals; WRED or equivalent is applied to lossy classes; inference queues do not reach 100% under normal conditions.
2. **Partial Compliance:** ECN marking is configured but activates above 70% depth, or queue monitoring interval exceeds 1 second.
3. **Non-Compliance:** No active queue management is applied, or inference queues routinely reach 100% depth under normal conditions.

## Dependencies

- REQ-INF-CG-001
- REQ-INF-CG-007

## References

- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- IETF RFC 7567 — IETF Recommendations Regarding Active Queue Management
- `research/topics/lossless-ethernet.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
