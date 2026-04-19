# Requirement: REQ-TRN-EXT-001

## Title

North-South External Bandwidth Capacity

## Requirement Statement

The external network **SHALL** provide a minimum of 5 Tbps sustained and 10 Tbps burst north-south bandwidth to support continuous AI training data ingestion and model synchronization.

## Rationale

Hyperscale GPU clusters require 1–10+ Tbps of external bandwidth for continuous dataset ingestion and multi-region model synchronization. A 20,000-GPU training cluster running large-scale jobs requires high-volume data movement that, if constrained by insufficient external bandwidth, leaves GPUs starved for input data and reduces GPU utilization. Without a defined minimum, vendors may under-provision external capacity, creating a bottleneck that limits overall training throughput.

## Category

- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum sustained throughput | 5 Tbps north-south |
| Burst capacity | 10 Tbps north-south |
| Scalability target | ≥ 20 Tbps with fabric expansion |
| Maximum metro-path latency | < 1 ms round-trip |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates sustained 5 Tbps and burst 10 Tbps north-south throughput via lab test or reference architecture with measured results, with latency remaining below 1 ms round-trip at full load.
2. **Partial Compliance:** Vendor demonstrates sustained throughput below 5 Tbps or burst capacity below 10 Tbps, or cannot provide measured evidence for the stated capacity.
3. **Non-Compliance:** Vendor cannot meet the 5 Tbps sustained minimum or provides no measurable evidence of external bandwidth capacity.

## Dependencies

- REQ-INF-CG-001

## References

- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- OCP Open Rack Standards (external connectivity specifications)
- `research/topics/qos-traffic-classification.md`

---

*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
