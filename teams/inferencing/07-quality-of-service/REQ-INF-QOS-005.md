# Requirement: REQ-INF-QOS-005

## Title

Tail-Latency-Consistent Forwarding Treatment

## Requirement Statement

Tail-latency-sensitive services **SHALL** receive forwarding and queue treatment consistent with their service objectives, with per-hop queuing latency contribution not exceeding 50 microseconds under normal conditions.

## Rationale

Inference P99 latency is dominated by tail behavior — the worst 1% of requests determine user-perceived quality. Network queuing contributes directly to tail latency: if a single hop adds 500 microseconds of queuing delay during a transient burst, the end-to-end P99 latency spikes even though 99% of packets experienced sub-microsecond delay. Bounding per-hop queuing latency ensures that the network's contribution to tail latency is predictable and bounded, allowing the application to meet its end-to-end SLA.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum per-hop queuing latency | 50 microseconds for real-time inference class under normal conditions |
| Queue depth management | ECN or active queue management to prevent excessive queue buildup on inference class |
| Jitter bound | Per-hop jitter not exceeding 20 microseconds for real-time inference class |
| Measurement | Per-hop latency measurable via hardware timestamping where supported |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Per-hop queuing latency is within 50 microseconds for real-time inference under normal conditions; jitter is within 20 microseconds; ECN or AQM prevents queue buildup; per-hop latency is measurable.
2. **Partial Compliance:** Per-hop latency is between 50 and 100 microseconds, or jitter exceeds 20 microseconds, or per-hop measurement is not available.
3. **Non-Compliance:** Per-hop queuing latency is uncontrolled or unmeasured, or exceeds 100 microseconds during normal operation.

## Dependencies

- REQ-INF-QOS-004

## References

- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- IETF RFC 7567 — IETF Recommendations Regarding Active Queue Management
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
