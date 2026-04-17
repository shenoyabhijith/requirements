# Requirement: REQ-INF-RT-005

## Title

Route Convergence Impact on Inference Request Latency

## Requirement Statement

Route convergence events **SHALL NOT** cause inference request P99 latency to exceed 5x the unloaded baseline, with total convergence-related disruption bounded to 200 milliseconds for any single failure event.

## Rationale

Training workloads tolerate brief forwarding disruptions because collective operations can absorb a few hundred milliseconds of delay. Inference requests cannot — each request has a client waiting for a response within an SLA-defined latency budget. Route convergence that causes packet loss, reordering, or path instability translates directly into dropped requests, retransmissions, and latency spikes. The convergence mechanism must be fast enough and clean enough that client-facing latency impact is bounded and brief.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum convergence disruption | 200 milliseconds total (BFD detection + PIC failover) |
| P99 latency during convergence | Not exceeding 5x unloaded baseline |
| Request drop rate during convergence | Less than 0.1% of in-flight requests |
| Convergence detection | BFD with 50 ms intervals and multiplier of 3 |
| Path switchover | BGP PIC within 50 milliseconds of detection |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Convergence disruption within 200 milliseconds; P99 latency within 5x baseline; request drops below 0.1%; BFD at 150 ms detection; PIC failover at 50 ms.
2. **Partial Compliance:** Disruption is 200-500 milliseconds, or P99 exceeds 5x but remains below 10x, or request drops between 0.1% and 1%.
3. **Non-Compliance:** Convergence disruption exceeds 500 milliseconds, or request drops exceed 1%, or P99 latency is unbounded during convergence.

## Dependencies

- REQ-INF-RT-001
- REQ-TRN-RT-003
- REQ-TRN-RT-007

## References

- IETF RFC 5880 (Bidirectional Forwarding Detection (BFD))
- IETF draft-ietf-rtgwg-bgp-pic (BGP Prefix Independent Convergence)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
