# Requirement: REQ-TRN-SL-007

## Title

Redundant Leaf-to-Spine Uplink Connectivity

## Requirement Statement

Each leaf switch **SHALL** provide redundant uplink connectivity to the spine layer with a minimum of 4 spine uplinks per leaf switch, distributed across at least 4 independent spine switches.

## Rationale

Multiple uplinks from each leaf switch to independent spine switches provide path diversity for ECMP load balancing and ensure that the loss of any single spine switch or uplink does not isolate the leaf or create a congestion bottleneck. With a minimum of 4 uplinks, the fabric retains 75% of its uplink capacity after a single spine failure, which is sufficient to sustain collective operations without significant performance degradation during convergence.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spine uplinks per leaf | 4 |
| Minimum independent spine switches per leaf | 4 |
| Uplink speed | Consistent with spine port speed (minimum 400 Gbps per uplink) |
| Capacity after single spine failure | At least 75% of baseline uplink bandwidth |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a minimum of 4 uplinks per leaf switch, each connected to a different spine switch, with 400 Gbps or greater per uplink, and documents residual bandwidth after single spine failure.
2. **Partial Compliance:** Vendor provides 3 uplinks per leaf or connects multiple uplinks to the same spine switch, with documented justification and capacity analysis.
3. **Non-Compliance:** Vendor provides fewer than 3 spine uplinks per leaf, or uplinks terminate on fewer than 3 independent spine switches.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-006

## References

- RFC 2992 — Analysis of an Equal-Cost Multi-Path Algorithm
- RFC 7938 — Use of BGP for Routing in Large-Scale Data Centers
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
