# Requirement: REQ-TRN-CG-016

## Title

Congestion Event Identification Granularity

## Requirement Statement

Congestion events **SHALL** be detectable at sufficient granularity to identify the affected rail, pod, rack, or service, with per-port per-queue congestion visibility on 100% of leaf and spine switches.

## Rationale

When congestion occurs, operators must quickly determine where it is (which rail, pod, or rack), what is causing it (which flows or traffic class), and what is affected (which training jobs). Aggregate fabric-level congestion metrics are insufficient — they show that congestion exists but not where to intervene. Per-port, per-queue visibility enables operators to pinpoint the congestion source, correlate it with the affected failure domain, and take targeted action rather than making fabric-wide changes that may cause unintended side effects.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Visibility granularity | Per-port, per-queue congestion counters on 100% of leaf and spine switches |
| Location identification | Congestion events correlated to rail, pod, rack, and service based on port and queue identity |
| Required counters | Queue depth (current and peak), ECN-marked packets, PFC pause frames (Tx and Rx), tail drops, and retransmissions |
| Export interval | Counters exported at intervals of 5 seconds or less per REQ-TRN-CG-007 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Per-port, per-queue congestion counters (queue depth, ECN marks, PFC pauses, drops, retransmissions) are available on 100% of leaf and spine switches; counters are correlated to rail/pod/rack/service; export interval is 5 seconds or less.
2. **Partial Compliance:** Congestion counters are available but only at per-port granularity (not per-queue), or correlation to failure domains is not automated.
3. **Non-Compliance:** Congestion visibility is limited to device-level aggregates, or counters are not available on all switches.

## Dependencies

- REQ-TRN-CG-007

## References

- RFC 9232 — Network Telemetry Framework
- `research/topics/streaming-telemetry.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
