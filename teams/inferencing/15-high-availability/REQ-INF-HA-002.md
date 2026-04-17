# Requirement: REQ-INF-HA-002

## Title

Redundancy Across Compute, Network, and Load-Balancing Layers

## Requirement Statement

Inference traffic paths **SHALL** support redundancy across compute, network, and load-balancing layers, with no single point of failure in any layer of the inference serving path.

## Rationale

The inference serving path spans multiple layers — client traffic enters through load balancers, traverses the network fabric, and reaches GPU compute nodes running model-serving instances. A single point of failure in any layer means that one component failure takes down the entire path. Redundancy at every layer ensures that traffic can be rerouted around a failure at any point without service interruption, whether the failure is in a load balancer, a network switch, or a compute node.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Compute redundancy | Inference models served by a minimum of 2 GPU compute nodes per model instance |
| Network redundancy | Minimum 2 independent paths from load balancer to each compute node |
| Load balancer redundancy | Active-active or active-standby load balancer pair with sub-1-second failover |
| Gateway redundancy | Redundant gateway/border devices with no single gateway whose failure isolates inference services |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No single point of failure exists across compute, network, and load-balancing layers; each model is served by at least 2 compute nodes; at least 2 independent network paths exist; load balancers are redundant with sub-1-second failover.
2. **Partial Compliance:** Redundancy exists in most layers but one layer has a single point of failure, or load balancer failover exceeds 1 second.
3. **Non-Compliance:** Single points of failure exist in multiple layers, or inference traffic relies on a single non-redundant path.

## Dependencies

- REQ-INF-HA-001

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
