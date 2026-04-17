# Requirement: REQ-TRN-SF-009

## Title

ECMP Path Diversity and Adaptive Routing for Training Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum of 64 equal-cost paths between any two leaf switches, and **SHOULD** support adaptive routing or packet spraying to optimize load distribution for training collective traffic.

## Rationale

Training collective operations generate elephant flows with low entropy in RDMA headers, causing naive 5-tuple ECMP hashing to polarize traffic onto a subset of spine links. At 20,000 GPU scale with 64-port spine switches, 64-way ECMP ensures baseline path diversity, but static hashing alone is insufficient for all-reduce traffic patterns. Adaptive routing (per-flowlet or per-packet path selection based on real-time queue depth) or packet spraying distributes training traffic more evenly, reducing hot spots that trigger PFC pauses. Research shows adaptive routing improves fabric utilization by up to 33% and reduces job completion time by up to 28% compared to static ECMP.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum ECMP path count | 64 equal-cost paths |
| Adaptive routing support | Per-flowlet or per-packet, based on queue depth or congestion signals |
| ECMP hashing | Configurable hash fields including inner headers for encapsulated traffic |
| Path utilization variance | Not exceeding 10% across spine links under all-reduce traffic |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates at least 64-way ECMP with adaptive routing or packet spraying enabled, achieving link utilization variance of 10% or less across spine links under all-reduce training traffic patterns.
2. **Partial Compliance:** 64-way ECMP is supported but adaptive routing is not available; static ECMP achieves utilization variance of 15% or less. Or adaptive routing is supported but ECMP width is between 32 and 64.
3. **Non-Compliance:** ECMP path count is below 32, or link utilization variance exceeds 25% under training collective traffic, indicating persistent hash polarization.

## Dependencies

- REQ-TRN-SF-001
- REQ-TRN-SF-007

## References

- IETF RFC 2992 (Analysis of an ECMP Algorithm)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
