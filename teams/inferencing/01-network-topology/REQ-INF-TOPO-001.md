# Requirement: REQ-INF-TOPO-001

## Title

Inferencing Pod Scale-Unit Size

## Requirement Statement

The network fabric **SHALL** define a pod as the fundamental scale unit containing a minimum of 16 and a maximum of 32 GPU compute nodes, where each pod operates as a self-contained failure domain with dedicated leaf and spine switches sized for latency-sensitive inference workloads.

## Rationale

Inference services are latency-sensitive and typically smaller per model than training jobs, making compact pods a better fit for bounding failure-domain blast radius. When a pod is too large, a single spine or leaf failure disrupts more co-located inference services, inflating tail latency (p99) and time to first token (TTFT) across a wider set of endpoints. Smaller, well-defined pods allow the scheduler to isolate models within failure domains, improving per-service availability and keeping GPU utilization high.

## Category

- **Domain:** Network Topology
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum GPU compute nodes per pod | 16 nodes |
| Maximum GPU compute nodes per pod | 32 nodes |
| Leaf switches per pod | Dedicated to the pod; not shared across pods |
| Spine switches per pod | Dedicated to the pod; not shared across pods |
| Maximum fabric scale | 20,000 GPUs without topology redesign |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor documents a pod definition containing 16-32 GPU compute nodes with dedicated leaf and spine switches per pod, and confirms the design scales to 20,000 GPUs without requiring a topology change.
2. **Partial Compliance:** Vendor defines a pod structure but supports fewer than 16 or more than 32 nodes per pod, or shares spine switches across pod boundaries.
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
*Team: Inferencing*
*Date Created: 2026-03-18*
*Last Updated: 2026-03-18*
*Status: Draft*
