# Requirement: REQ-TRN-SL-022

## Title

Congestion Minimization for Collective Communication Patterns

## Requirement Statement

The training spine-leaf architecture **SHALL** minimize congestion during sustained all-to-all, many-to-many, and collective communication patterns.

## Rationale

Training workloads at scale produce all-to-all and many-to-many traffic patterns during gradient synchronization, parameter distribution, and data-parallel communication. Congestion during these phases causes GPU stalls that propagate across the entire training job, degrading job completion time. The spine-leaf architecture must distribute load effectively to prevent persistent congestion under these traffic profiles.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic patterns supported | All-to-all, many-to-many, all-reduce, all-gather, reduce-scatter |
| Maximum sustained congestion-induced throughput loss | Shall not exceed 5% under collective traffic patterns |
| ECMP path diversity | Minimum equal to the number of spine switches per pod |
| Queue depth utilization under load | Shall not exceed 80% of available buffer at any spine port during steady-state collective operations |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates less than 5% throughput degradation during sustained all-to-all and collective communication patterns across the full training pod, with no persistent congestion hotspots at the spine tier.
2. **Partial Compliance:** Vendor achieves less than 10% throughput degradation under collective patterns, or demonstrates congestion control mechanisms that mitigate hotspots within 100 milliseconds.
3. **Non-Compliance:** Sustained throughput degradation exceeds 10% during collective communication patterns, or persistent congestion hotspots form at specific spine paths.

## Dependencies

- REQ-TRN-SL-021

## References

- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
