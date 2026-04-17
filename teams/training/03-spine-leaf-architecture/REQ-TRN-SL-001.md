# Requirement: REQ-TRN-SL-001

## Title

Spine-Leaf Architecture as Primary East-West Fabric

## Requirement Statement

The data center network **SHALL** implement a spine-leaf (Clos) architecture as the primary east-west fabric for the GPU compute environment, providing uniform hop count and predictable latency between all leaf switches.

## Rationale

Distributed training workloads generate intensive east-west traffic during collective operations such as all-reduce and all-gather. A spine-leaf topology delivers symmetric, predictable hop counts between any two leaf switches, which minimizes latency variation and simplifies load balancing across the fabric. Alternative topologies introduce asymmetric paths that complicate traffic engineering and degrade GPU utilization during large-scale collective operations.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Topology type | Multi-stage Clos (spine-leaf) |
| Hop count (leaf-to-leaf) | Uniform across all leaf pairs within a pod |
| Path symmetry | All leaf-to-leaf paths traverse the same number of hops |
| Minimum spine count per pod | Sufficient to meet non-blocking or approved oversubscription targets |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor proposes a spine-leaf Clos architecture with documented uniform hop count for all leaf-to-leaf paths, covering the full GPU compute environment.
2. **Partial Compliance:** Vendor proposes a spine-leaf architecture but introduces asymmetric paths or exceptions for certain traffic classes without engineering justification.
3. **Non-Compliance:** Vendor proposes a non-Clos topology (e.g., traditional three-tier core-aggregation-access) or a topology with variable hop counts and no mitigation plan.

## Dependencies

- REQ-TRN-TOPO-001

## References

- RFC 7938 — Use of BGP for Routing in Large-Scale Data Centers
- IEEE 802.3df-2024 — 800 Gigabit Ethernet
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
