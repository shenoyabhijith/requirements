# Requirement: REQ-TRN-TOPO-001

## Title

Pod Scale-Unit Size

## Requirement Statement

The network fabric **SHALL** define a pod as the fundamental scale unit containing a minimum of 32 and a maximum of 64 GPU compute nodes, where each pod operates as a self-contained failure domain with dedicated leaf and spine switches.

## Rationale

Distributed training jobs are scheduled across pods, so the pod boundary determines failure-domain scope, job placement constraints, and cabling complexity. A pod that is too small limits the size of jobs that can run within a single failure domain, increasing cross-pod collective traffic and tail latency. A pod that is too large expands the blast radius of a single spine or leaf failure, risking disruption to more running jobs and reducing overall GPU utilization.

## Category

- **Domain:** Network Topology
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum GPU compute nodes per pod | 32 nodes |
| Maximum GPU compute nodes per pod | 64 nodes |
| Leaf switches per pod | Dedicated to the pod; not shared across pods |
| Spine switches per pod | Dedicated to the pod; not shared across pods |
| Maximum fabric scale | 20,000 GPUs without topology redesign |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor documents a pod definition containing 32-64 GPU compute nodes with dedicated leaf and spine switches per pod, and confirms the design scales to 20,000 GPUs without requiring a topology change.
2. **Partial Compliance:** Vendor defines a pod structure but supports fewer than 32 nodes per pod, or shares spine switches across pod boundaries.
3. **Non-Compliance:** Vendor does not define a pod-based scale unit, or the proposed topology cannot reach 20,000 GPUs without a fundamental redesign.

## Dependencies

- None

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- IEEE 802.3df-2024 (800 Gbps Ethernet)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-03-18*
*Last Updated: 2026-03-18*
*Status: Draft*
