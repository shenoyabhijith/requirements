# Requirement: REQ-TRN-LB-014

## Title

ECMP Hash Distribution Fairness

## Requirement Statement

The ECMP hash algorithm **SHALL** distribute flows across all available equal-cost paths such that no single path carries more than 150% of the average per-path load under steady-state conditions with a minimum of 100 concurrent flows.

## Rationale

Poor hash distribution causes flow polarization, where a disproportionate number of flows are mapped to the same physical path while other paths remain underutilized. In AI workloads, polarized paths become congested and trigger ECN marking or PFC pauses, degrading RDMA throughput and increasing collective operation completion time. A well-distributed hash ensures that the fabric's aggregate bisection bandwidth is used effectively rather than bottlenecked on a subset of links.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum per-path imbalance | No path carries more than 150% of the average load across all equal-cost paths |
| Measurement conditions | Steady-state operation with a minimum of 100 concurrent flows |
| Hash input fields | Minimum: source IP, destination IP, source port, destination port, and protocol |
| Hash algorithm | Non-trivial hash (e.g., CRC-based or equivalent) that avoids systematic collisions across topology tiers |
| Polarization avoidance | Hash seed or per-switch randomization to prevent identical hash decisions at successive forwarding hops |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that under steady-state conditions with at least 100 concurrent flows, no equal-cost path carries more than 150% of the average per-path load; hash inputs include the five-tuple at minimum; hash polarization is avoided across successive forwarding hops through per-switch seed or equivalent mechanism.
2. **Partial Compliance:** Vendor supports ECMP hashing but per-path imbalance exceeds 150% of average, or hash inputs are limited to fewer than five-tuple fields, or no polarization avoidance mechanism is implemented.
3. **Non-Compliance:** Vendor does not support ECMP hashing, or all flows are forwarded on a single path regardless of available equal-cost alternatives.

## Dependencies

- REQ-TRN-LB-013

## References

- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- RFC 6790 (The Use of Entropy Labels in MPLS Forwarding)
- `research/topics/adaptive-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
