# Requirement: REQ-TRN-HA-002

## Title

Redundant Physical and Logical Paths per Training Node

## Requirement Statement

Each training node **SHALL** maintain at least 2 independent physical and logical paths to the network fabric, with failover completing within 50 milliseconds, such that no single link or port failure isolates the node from the fabric.

## Rationale

GPU compute nodes in a training cluster each carry multiple high-bandwidth RDMA flows that are part of active collective operations. If a node has only a single path to the fabric, any link or port failure on that path terminates all collective operations involving that node, potentially crashing the entire training job. Redundant paths ensure that traffic is rerouted transparently, keeping the node reachable and the training job alive during single-failure events.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum path count | At least 2 independent physical paths per GPU compute node to the fabric |
| Path independence | Redundant paths SHALL traverse separate physical links, separate ports, and where possible separate leaf switches |
| Failover behavior | Traffic rerouted to surviving path(s) within 50 milliseconds of failure detection |
| Capacity after failure | Surviving path(s) SHALL provide a minimum of 50% of the node's designed aggregate bandwidth |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Every GPU compute node has at least 2 independent physical paths to the fabric traversing separate links and ports; failover completes within 50 milliseconds; surviving paths provide at least 50% of designed bandwidth.
2. **Partial Compliance:** Redundant paths exist but share a common failure domain (same leaf switch, same line card), or failover exceeds 50 milliseconds, or surviving bandwidth is below 50%.
3. **Non-Compliance:** Any GPU compute node has only a single physical path to the fabric, or redundant paths are not verified.

## Dependencies

- REQ-TRN-HA-001

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- RFC 5880 — Bidirectional Forwarding Detection (BFD)
- `research/topics/high-availability-convergence.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
