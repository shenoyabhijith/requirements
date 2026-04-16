# Requirement: REQ-INF-SL-005

## Title

Symmetric Hop-Count Paths for Inference Spine and Leaf Placement

## Requirement Statement

Spine and leaf placement for inference environments **SHALL** minimize path inefficiency and operational complexity by ensuring all leaf-to-leaf paths traverse the same number of hops within a given tier.

## Rationale

Asymmetric path lengths create uneven latency and complicate troubleshooting, load balancing, and capacity planning. In an inference fabric serving real-time requests, consistent hop counts between any two leaf switches ensure predictable latency and simplify ECMP path selection. Symmetric placement also reduces cabling complexity and operational errors during maintenance.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Hop-count symmetry | All leaf-to-leaf paths within a tier SHALL traverse an equal number of hops |
| Maximum hop count (two-tier) | 3 hops (leaf-spine-leaf) |
| Maximum hop count (three-tier) | 5 hops (leaf-spine-super-spine-spine-leaf) |
| Path variance | Zero hop-count variance between any two leaf switches within the same tier |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a fabric topology where all leaf-to-leaf paths within a tier have identical hop counts and provides topology documentation confirming symmetric placement.
2. **Partial Compliance:** Vendor achieves symmetric hop counts for 90% or more of leaf-to-leaf paths but has minor asymmetry due to topology constraints.
3. **Non-Compliance:** Fabric design includes asymmetric hop counts across leaf-to-leaf paths, or vendor cannot document path symmetry.

## Dependencies

- REQ-INF-SL-001

## References

- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
