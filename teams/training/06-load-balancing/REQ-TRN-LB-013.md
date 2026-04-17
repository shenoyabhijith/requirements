# Requirement: REQ-TRN-LB-013

## Title

ECMP Path Diversity Across Spine Tier

## Requirement Statement

The switching fabric **SHALL** provide a minimum of 64 equal-cost paths between any two leaf switches connected to the same spine tier, ensuring that no single link failure reduces available path count below 75% of the designed maximum.

## Rationale

Distributed training collective operations and inferencing fan-out queries generate high-bandwidth flows that must be spread across many parallel paths to avoid congestion on any single link. Insufficient path diversity forces traffic onto a small number of shared links, creating hot spots that increase tail latency and reduce GPU utilization. Maintaining at least 75% of designed paths after a single link failure ensures that the fabric continues to distribute load effectively during maintenance windows and unplanned outages.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum equal-cost paths | 64 between any two leaf switches in the same spine tier |
| Path diversity after single link failure | At least 75% of designed maximum paths remain available |
| Path symmetry | Forward and reverse paths SHALL traverse the same spine tier to avoid asymmetric latency |
| Verification method | Traceroute or equivalent path enumeration tool confirms path count under normal and failure conditions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates at least 64 equal-cost paths between any two leaf switches in the same spine tier; a single link failure reduces available paths by no more than 25%; forward and reverse path symmetry is maintained; path count is verifiable through traceroute or equivalent tooling.
2. **Partial Compliance:** Vendor provides multipath forwarding but with fewer than 64 equal-cost paths, or path diversity drops below 75% after a single link failure, or path symmetry is not guaranteed.
3. **Non-Compliance:** Vendor provides single-path forwarding between leaf switches, or the design does not support equal-cost multipath across the spine tier.

## Dependencies

- REQ-TRN-RT-002

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers (Section 5, ECMP guidance)
- RFC 2992 — Analysis of an Equal-Cost Multi-Path Algorithm
- `research/topics/adaptive-routing.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
