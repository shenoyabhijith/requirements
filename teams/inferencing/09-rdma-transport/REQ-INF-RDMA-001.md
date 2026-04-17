# Requirement: REQ-INF-RDMA-001

## Title

RDMA Support for Tensor Parallelism in Inference

## Requirement Statement

The network infrastructure **SHALL** support RDMA transport for tensor-parallel inference across multiple GPUs with intra-request latency not exceeding 10 microseconds between any two GPUs participating in the same tensor-parallel group.

## Rationale

Large language model inference increasingly uses tensor parallelism to split a single model across multiple GPUs, reducing time-to-first-token and enabling deployment of models that exceed single-GPU memory. Each inference request triggers multiple RDMA transfers between GPUs in the tensor-parallel group as intermediate activations are exchanged. Unlike training, where collective operations are batched over large data volumes, inference tensor-parallel transfers are small and latency-critical because each transfer directly adds to per-request response time. Exceeding 10 microseconds of network latency per hop degrades tail latency and violates typical real-time serving SLAs.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport protocol | RDMA over Converged Ethernet v2 (RoCEv2) or equivalent |
| Intra-request RDMA latency | Shall not exceed 10 microseconds (P99) between GPUs in the same tensor-parallel group |
| Tensor-parallel group size | Minimum 8 GPUs across up to 2 GPU compute nodes |
| Transfer size | Typical range 64 KB to 4 MB per activation exchange |
| Packet loss rate | 0% under normal operating conditions |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates P99 RDMA latency of 10 microseconds or less between GPUs in an 8-GPU tensor-parallel group spanning 2 GPU compute nodes, under concurrent inference serving load representative of production.
2. **Partial Compliance:** Vendor achieves P99 RDMA latency between 10 and 15 microseconds, or meets the 10-microsecond target only within a single GPU compute node but not across nodes.
3. **Non-Compliance:** P99 RDMA latency exceeds 15 microseconds between GPUs in the tensor-parallel group, or RDMA transport is not supported for inference workloads.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-INF-RDMA-004

## References

- InfiniBand Trade Association — RoCEv2 Specification
- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*  
*Team: Inferencing*  
*Date Created: 2026-04-13*  
*Last Updated: 2026-04-13*  
*Status: Draft*
