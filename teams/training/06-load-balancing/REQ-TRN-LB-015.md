# Requirement: REQ-TRN-LB-015

## Title

Adaptive Routing for Congestion-Aware Path Selection

## Requirement Statement

The switching fabric **SHOULD** support adaptive routing or congestion-aware path selection that dynamically redirects traffic away from congested links within 10 milliseconds of detecting congestion.

## Rationale

Static ECMP distributes flows based on a hash of packet headers without considering real-time link utilization. When multiple elephant flows from collective operations hash to the same path, that path becomes congested while parallel paths remain idle. Adaptive routing monitors congestion signals — such as queue depth, ECN marking rate, or link utilization — and shifts traffic to less-loaded paths. For training workloads with sustained large flows spanning thousands of GPUs, adaptive routing significantly improves fabric utilization and reduces tail latency caused by transient hot spots.

## Category

- **Domain:** Load Balancing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Congestion detection latency | Path adjustment initiated within 10 milliseconds of congestion detection |
| Congestion signals | Queue depth, ECN marking rate, or link utilization at minimum |
| Granularity | Per-flow, per-flowlet, or per-packet adaptive selection |
| Reordering mitigation | Mechanism to prevent or minimize packet reordering when redirecting traffic (flowlet gap detection or equivalent) |
| Observability | Per-path utilization and adaptive routing event counters exposed via telemetry |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates adaptive routing that detects congestion via queue depth, ECN rate, or link utilization and adjusts path selection within 10 milliseconds; a reordering mitigation mechanism is in place; per-path utilization and adaptive routing event counters are available via telemetry.
2. **Partial Compliance:** Vendor supports adaptive routing but congestion response time exceeds 10 milliseconds, or reordering mitigation is absent, or adaptive routing telemetry is not available.
3. **Non-Compliance:** Vendor does not support any form of congestion-aware path selection, and all forwarding decisions are based solely on static hash assignment.

## Dependencies

- REQ-TRN-LB-013
- REQ-TRN-LB-014

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/adaptive-routing.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
