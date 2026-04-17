# Requirement: REQ-TRN-GPU-004

## Title

One-to-One NIC-to-GPU Backend Connectivity for Training

## Requirement Statement

The backend network design **SHALL** provide one dedicated NIC per GPU, maintaining a 1:1 NIC-to-GPU ratio for all inter-node training collective communication.

## Rationale

During training collective operations, all GPUs communicate simultaneously across the network during gradient synchronization barriers. A 1:1 NIC-to-GPU ratio is mandatory for training because every GPU must independently sustain full bandwidth during all-reduce operations. Sharing NICs across GPUs creates bandwidth contention at the most latency-sensitive point in the training pipeline, directly reducing GPU utilization and extending job completion time. The 1:1 ratio is the consensus industry standard for training-class GPU compute nodes.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| NIC-to-GPU ratio | 1:1 |
| Minimum NIC bandwidth per GPU | 400 Gbps |
| NIC placement | Each NIC dedicated to a single GPU with direct PCIe or CXL connectivity |
| Total NICs per 8-GPU compute node | 8 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a 1:1 NIC-to-GPU mapping with each NIC providing dedicated 400 Gbps or greater bandwidth to its assigned GPU, verified under sustained all-reduce traffic where all GPUs communicate simultaneously.
2. **Partial Compliance:** Vendor provides 1:1 NIC-to-GPU mapping but NICs share PCIe root complexes, resulting in measurable bandwidth contention during simultaneous all-reduce operations.
3. **Non-Compliance:** NIC-to-GPU ratio is less than 1:1, or effective per-GPU bandwidth drops below 400 Gbps during concurrent collective operations.

## Dependencies

- REQ-TRN-GPU-001

## References

- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
