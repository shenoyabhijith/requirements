# Requirement: REQ-INF-CG-003

## Title

Maximum p99 Queuing Latency on RDMA Inference Traffic Under Incast

## Requirement Statement

The backend network infrastructure **SHALL** sustain a p99 per-hop queuing latency of no more than 10 microseconds on RDMA model-parallel inference traffic under a 32:1 incast load pattern with ECN enabled, measured at full line rate over a continuous test duration of 60 seconds.

## Rationale

Inference decode-phase latency accumulates across multiple network hops for tensor-parallel requests; a 10 microsecond p99 per-hop queuing bound ensures that network queuing contributes at most tens of microseconds to time-to-first-token (TTFT) across a multi-tier backend fabric, preserving SLA headroom for GPU compute and memory access time. Unlike training, where latency spikes are absorbed by the collective synchronization model, inference requests are independent and user-facing — a single high-latency hop is immediately visible to the end user as a TTFT SLA violation. Without a testable per-hop queuing latency bound, vendors cannot be evaluated on the actual latency impact of their congestion management design under realistic inference incast conditions.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum p99 per-hop queuing latency | ≤ 10 microseconds |
| Incast fan-in ratio | 32:1 (32 senders to 1 receiver port) |
| Test load | Full line rate on all participating ports |
| Test duration | 60 seconds continuous |
| Required mechanisms | ECN enabled on all backend switch ports during test |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test with hardware timestamping or external test equipment that p99 per-hop queuing latency on RDMA inference traffic remains at or below 10 microseconds under a 32:1 incast pattern at full line rate for 60 seconds continuous, with ECN enabled, and provides per-hop latency distribution data as evidence.
2. **Partial Compliance:** Vendor achieves ≤ 10 microsecond p99 queuing latency under lower incast ratios (e.g., 8:1 or 16:1) but cannot demonstrate compliance at 32:1, or achieves the threshold only at reduced line rates below 100% of port capacity.
3. **Non-Compliance:** Vendor cannot demonstrate ≤ 10 microsecond p99 per-hop queuing latency under 32:1 incast at full line rate, or does not support the hardware timestamping or per-hop latency measurement needed to verify compliance.

## Dependencies

- REQ-INF-CG-001 (ECN thresholds — ECN must be enabled and tuned for the test to reflect production inference conditions)
- REQ-INF-CG-002 (PFC watchdog — watchdog must be active during test to prevent pause storms from masking queuing latency)

## References

- IETF RFC 3168 (Explicit Congestion Notification)
- IEEE 802.1Qbb (Priority-based Flow Control)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
