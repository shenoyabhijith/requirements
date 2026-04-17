# Requirement: REQ-INF-GPU-004

## Title

One-to-One NIC-to-GPU Backend Connectivity for Inferencing

## Requirement Statement

The backend network design **SHALL** provide one dedicated NIC per GPU, maintaining a 1:1 NIC-to-GPU ratio for all inter-node inferencing communication.

## Rationale

Each GPU in a distributed inference deployment must have a dedicated network path to avoid contention during concurrent model-parallel communication. Sharing NICs across multiple GPUs halves effective per-GPU bandwidth and introduces contention that increases tail latency unpredictably. The 1:1 NIC-to-GPU ratio is the industry-standard design for GPU compute nodes and ensures that each GPU can independently saturate its allocated backend bandwidth without competing for NIC resources.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| NIC-to-GPU ratio | 1:1 |
| Minimum NIC bandwidth per GPU | 400 Gbps |
| NIC placement | Each NIC dedicated to a single GPU with direct PCIe or CXL connectivity |
| Total NICs per 8-GPU compute node | 8 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a 1:1 NIC-to-GPU mapping with each NIC providing dedicated 400 Gbps or greater bandwidth to its assigned GPU, with direct PCIe connectivity and no shared NIC resources between GPUs.
2. **Partial Compliance:** Vendor provides 1:1 NIC-to-GPU mapping but NICs share PCIe root complexes or bus bandwidth, resulting in measurable contention under concurrent GPU communication.
3. **Non-Compliance:** NIC-to-GPU ratio is less than 1:1 (e.g., 4 NICs shared across 8 GPUs), or NIC bandwidth is shared across multiple GPUs.

## Dependencies

- REQ-INF-GPU-001

## References

- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
