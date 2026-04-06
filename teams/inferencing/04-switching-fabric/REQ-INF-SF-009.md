# Requirement: REQ-INF-SF-009

## Title

ECMP Path Diversity for Inferencing Switching Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum of 64 equal-cost paths between any two leaf switches to ensure adequate load distribution across the spine tier for inferencing traffic.

## Rationale

ECMP path diversity determines how effectively traffic is distributed across spine switches. Insufficient path count leads to hash polarization where elephant flows from GPU-to-GPU communication concentrate on a subset of spine links, creating hot spots that trigger congestion and PFC pauses. At 20,000 GPU scale with 64-port spine switches, 64-way ECMP ensures that traffic is distributed across all available spine paths, preventing localized congestion that would degrade inference tail latency. Naive 5-tuple hashing with low ECMP width fails for AI workloads due to low entropy in RDMA traffic patterns.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum ECMP path count | 64 equal-cost paths |
| ECMP hashing | Configurable hash fields including inner headers for encapsulated traffic |
| Load balance granularity | Per-flowlet or per-packet (adaptive) preferred over per-flow |
| Path utilization variance | Not exceeding 15% across all spine links under uniform traffic |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates at least 64 equal-cost paths between any two leaf switches with configurable hash fields, achieving link utilization variance of 15% or less across spine links under uniform random traffic.
2. **Partial Compliance:** ECMP path count is between 32 and 64, or utilization variance exceeds 15% but does not exceed 25% under uniform traffic.
3. **Non-Compliance:** ECMP path count is below 32, or the fabric exhibits persistent hash polarization causing more than 25% utilization variance across spine links.

## Dependencies

- REQ-INF-SF-001
- REQ-INF-SF-007

## References

- IETF RFC 2992 (Analysis of an ECMP Algorithm)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
