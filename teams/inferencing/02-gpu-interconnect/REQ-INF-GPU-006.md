# Requirement: REQ-INF-GPU-006

## Title

Rail-Optimized Topology Alignment for Inferencing

## Requirement Statement

The backend network **SHOULD** implement a rail-optimized topology that connects each GPU NIC position across all compute nodes to a dedicated leaf switch plane, with 1:1 oversubscription within each rail at the GPU-to-leaf tier.

## Rationale

Rail-optimized topologies align the network with the repeated GPU/NIC communication patterns found in GPU compute nodes, creating predictable paths for collective-operation traffic and reducing spine switch count. Each rail forms an independent network plane where a switch failure affects only GPUs at that rail position rather than entire compute nodes, providing smaller and more predictable failure domains. At 20,000 GPU scale, rail optimization simplifies scaling and reduces the total number of spine switches needed compared to traditional ToR-based designs.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Oversubscription within each rail (GPU-to-leaf) | 1:1 (non-blocking) |
| Number of rails per compute node | Equal to the number of GPUs per node (typically 8) |
| Leaf switch dedication | Each leaf switch serves one rail position across multiple nodes |
| Failure isolation | Single switch failure affects only one rail position |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a rail-optimized topology with 1:1 oversubscription at the GPU-to-leaf tier, where each NIC position connects to a dedicated leaf switch plane, with verified failure isolation per rail.
2. **Partial Compliance:** Vendor implements rail alignment but with oversubscription between 1:1 and 1.5:1 at the GPU-to-leaf tier, or failure isolation is not fully contained within a single rail.
3. **Non-Compliance:** Backend topology does not align with GPU NIC positions, or oversubscription within a rail exceeds 1.5:1 at the GPU-to-leaf tier.

## Dependencies

- REQ-INF-GPU-001
- REQ-INF-GPU-004

## References

- `research/topics/rail-optimized-topologies.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
