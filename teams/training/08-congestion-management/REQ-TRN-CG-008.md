# Requirement: REQ-TRN-CG-008

## Title

Predictable East-West Performance Under Peak Conditions

## Requirement Statement

The fabric **SHALL** maintain predictable performance for east-west training traffic with P99 latency not exceeding 2x the unloaded baseline under normal and reasonably foreseeable peak conditions.

## Rationale

Training traffic is predominantly east-west — GPU-to-GPU flows across the leaf-spine fabric for collective operations. If east-west latency becomes unpredictable under load, collective synchronization suffers because each gradient step is gated by the slowest flow. Predictable performance means that latency and throughput remain within defined bounds even during peak traffic periods such as synchronized AllReduce bursts, checkpoint writes, and job scheduling transitions.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| P99 latency bound | Not exceeding 2x unloaded baseline under peak conditions |
| Throughput stability | Aggregate east-west throughput SHALL NOT degrade more than 10% during peak conditions |
| Peak conditions defined | Synchronized AllReduce across 100% of fabric, concurrent checkpoint writes, and job scheduling transitions |
| Measurement method | Continuous latency and throughput measurement during peak load injection |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates P99 east-west latency not exceeding 2x unloaded baseline and throughput degradation not exceeding 10% under peak conditions including synchronized AllReduce, concurrent checkpoints, and job transitions.
2. **Partial Compliance:** P99 latency exceeds 2x but remains below 5x baseline, or throughput degrades between 10% and 20% during peak.
3. **Non-Compliance:** P99 latency exceeds 5x baseline during peak, or throughput degrades more than 20%, or performance is not measured under peak conditions.

## Dependencies

- REQ-TRN-CG-003
- REQ-TRN-CG-004

## References

- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/gpu-collective-operations.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
