# Requirement: REQ-TRN-HA-001

## Title

No Single Point of Failure in Fabric Layers

## Requirement Statement

The training network fabric **SHALL** be designed with no single point of failure in the spine, leaf, or interconnect layers, with minimum N+1 spine switch redundancy per fabric plane and at least 2 independent paths per compute node.

## Rationale

A single point of failure in any fabric layer means that one device failure can partition the network, isolating GPU compute nodes and terminating active training jobs. At 20,000-GPU scale, training jobs represent days of sunk compute investment. Eliminating single points of failure across all fabric layers ensures that no single device loss causes a network partition, protecting both active workloads and the capital investment in compute time.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Spine redundancy | Minimum N+1 spine switches per fabric plane |
| Leaf redundancy | Dual-homed or multi-homed GPU compute node connectivity; no leaf switch whose failure isolates any compute node |
| Interconnect redundancy | Redundant inter-pod and inter-plane links with no single link whose failure partitions the fabric |
| Failure verification | Design review SHALL identify and document all potential single points of failure with mitigation for each |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a design with documented N+1 spine redundancy, no leaf switch whose failure isolates a compute node, redundant inter-pod links, and a single-point-of-failure analysis with mitigation for every identified risk.
2. **Partial Compliance:** Vendor design eliminates single points of failure at the spine and leaf layers but has identified single points of failure in interconnect or management paths without documented mitigation.
3. **Non-Compliance:** Vendor design contains one or more unmitigated single points of failure in the spine, leaf, or interconnect layers.

## Dependencies

- None

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
