# Requirement: REQ-TRN-CG-012

## Title

Balanced Buffering to Avoid Excess Latency and Unnecessary Drops

## Requirement Statement

The design **SHOULD** avoid over-buffering that increases latency beyond 50 microseconds per hop and under-buffering that causes unnecessary drops or pause propagation beyond one switch hop.

## Rationale

Buffer depth is a trade-off: deep buffers absorb bursts but allow queues to build, adding latency; shallow buffers keep latency low but trigger PFC pauses or drops sooner. For RDMA workloads, the optimal point is enough buffer to absorb normal traffic bursts without triggering PFC, but not so much that queue buildup adds significant latency before ECN signals the sender to reduce rate. The design must strike this balance for each device role based on its position in the fabric and its traffic profile.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum per-hop queuing latency | 50 microseconds under normal operating conditions |
| PFC trigger avoidance | ECN-based rate reduction SHALL prevent PFC activation under normal congestion (non-failure conditions) |
| Pause propagation limit | PFC pauses SHALL NOT propagate beyond one switch hop from the congestion source under normal conditions |
| Buffer depth documentation | Per-device-role buffer depth documented with latency and PFC trade-off analysis |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates per-hop queuing latency below 50 microseconds under normal conditions; ECN prevents PFC activation during normal congestion; PFC pauses do not propagate beyond one hop; buffer depth trade-offs are documented per device role.
2. **Partial Compliance:** Per-hop latency exceeds 50 microseconds but remains below 100 microseconds, or PFC is occasionally triggered during normal congestion, or trade-off analysis is incomplete.
3. **Non-Compliance:** Per-hop queuing latency is unmeasured, or PFC pauses routinely propagate multiple hops during normal traffic, or buffer sizing is not documented.

## Dependencies

- REQ-TRN-CG-011
- REQ-TRN-CG-001

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/lossless-ethernet.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
