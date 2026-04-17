# Requirement: REQ-TRN-CG-006

## Title

Collective Operation Protection from Throughput Collapse

## Requirement Statement

Congestion behavior **SHALL** be engineered to protect collective operations from throughput collapse, with aggregate collective throughput not falling below 80% of baseline under any single-point congestion event.

## Rationale

Collective operations (AllReduce, AllGather, ReduceScatter) are the critical path for distributed training — all participating GPUs must synchronize at each step. When congestion causes throughput collapse on even a subset of flows, the entire collective stalls because the fastest GPUs wait for the slowest. Unlike typical data center traffic where individual flow degradation is acceptable, collective operations require that the aggregate group throughput remains stable. Congestion management must prevent cascade effects where one congested link degrades the entire collective.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Throughput floor during congestion | Aggregate collective throughput SHALL NOT fall below 80% of baseline under any single-point congestion event |
| Recovery time | Collective throughput SHALL recover to 90% of baseline within 5 seconds after congestion clears |
| Congestion scope | Protection applies to single-link congestion, single-port congestion, and incast congestion up to 128:1 ratio |
| DCQCN interaction | Transport-level rate reduction SHALL be proportional and SHALL NOT cause all flows to reduce to minimum rate simultaneously |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that aggregate collective throughput does not fall below 80% of baseline under single-point congestion events including 128:1 incast; throughput recovers to 90% within 5 seconds after congestion clears; DCQCN rate reduction is proportional across flows.
2. **Partial Compliance:** Collective throughput drops below 80% but remains above 60%, or recovery exceeds 5 seconds, or DCQCN causes disproportionate rate reduction on some flows.
3. **Non-Compliance:** Congestion events cause collective throughput collapse below 60% of baseline, or no mechanism exists to protect collective throughput during congestion.

## Dependencies

- REQ-TRN-CG-003
- REQ-TRN-CG-005

## References

- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/gpu-collective-operations.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
