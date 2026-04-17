# Requirement: REQ-TRN-GPU-007

## Title

Rail-Optimized Topology Alignment for Training

## Requirement Statement

The backend network **SHALL** implement a rail-optimized topology that connects each GPU NIC position across all compute nodes to a dedicated leaf switch plane, with 1:1 oversubscription within each rail at the GPU-to-leaf tier.

## Rationale

Training workloads at 20,000 GPU scale demand non-blocking bandwidth within each rail to sustain all-reduce collective operations at full line rate. Rail-optimized topologies align the network with the 8-GPU NIC arrangement in compute nodes, creating predictable traffic paths and smaller failure domains. Each rail forms an independent plane where a switch failure affects only GPUs at that rail position, not entire compute nodes. This architecture achieves 95% or greater scaling efficiency for dense transformer model training and reduces spine switch count compared to traditional ToR designs.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Oversubscription within each rail (GPU-to-leaf) | 1:1 (non-blocking) |
| Number of rails per compute node | Equal to the number of GPUs per node (typically 8) |
| Leaf switch dedication | Each leaf switch serves one rail position across multiple nodes |
| Failure isolation | Single switch failure affects only one rail position |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a rail-optimized topology with 1:1 oversubscription at the GPU-to-leaf tier, where each NIC position connects to a dedicated leaf switch plane, verified under sustained all-reduce traffic with failure isolation testing.
2. **Partial Compliance:** Rail alignment is implemented but oversubscription within a rail is between 1:1 and 1.2:1, or failure isolation is not fully contained to a single rail.
3. **Non-Compliance:** Backend topology does not align with GPU NIC positions, or oversubscription within any rail exceeds 1.2:1 at the GPU-to-leaf tier.

## Dependencies

- REQ-TRN-GPU-001
- REQ-TRN-GPU-004

## References

- `research/topics/rail-optimized-topologies.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
