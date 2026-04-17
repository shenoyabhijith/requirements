# Requirement: REQ-TRN-LB-016

## Title

Elephant Flow Detection and Distribution

## Requirement Statement

The switching fabric **SHOULD** detect elephant flows and distribute them across available paths using flowlet switching, packet spraying, or equivalent mechanisms to prevent sustained congestion on individual links.

## Rationale

AI training collective operations (AllReduce, AllGather) generate long-lived, high-bandwidth elephant flows that can saturate individual fabric links for seconds or minutes. A single elephant flow pinned to one ECMP path by a static hash can consume the entire link capacity, blocking other flows on the same path. Flowlet switching detects natural gaps in TCP or RoCEv2 traffic and remaps sub-flows to less-loaded paths, while packet spraying distributes packets across all paths regardless of flow boundaries. Either mechanism prevents single-link saturation without requiring changes to the application or transport protocol.

## Category

- **Domain:** Load Balancing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Elephant flow detection | Flows exceeding 1 Gbps sustained for more than 100 milliseconds classified as elephant flows |
| Distribution mechanism | Flowlet switching, packet spraying, or equivalent |
| Flowlet gap threshold | Configurable, default between 50 and 500 microseconds |
| Reordering tolerance | Mechanism SHALL NOT increase out-of-order packet rate beyond 0.1% of total packets for any individual flow |
| Telemetry | Elephant flow count, per-flow throughput, and distribution event counters available via telemetry |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor detects flows exceeding 1 Gbps sustained for more than 100 milliseconds as elephant flows; distributes them across available paths using flowlet switching, packet spraying, or equivalent; out-of-order packet rate does not exceed 0.1% per flow; elephant flow telemetry is available including flow count, throughput, and distribution events.
2. **Partial Compliance:** Vendor supports elephant flow distribution but detection thresholds are not configurable, or out-of-order rate exceeds 0.1%, or elephant flow telemetry is not available.
3. **Non-Compliance:** Vendor does not detect or redistribute elephant flows, and all flows remain pinned to their initial ECMP hash path regardless of size or duration.

## Dependencies

- REQ-TRN-LB-013
- REQ-TRN-LB-015

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- `research/topics/adaptive-routing.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
