# Requirement: REQ-TRN-GPU-006

## Title

GPU-Direct RDMA Support on Backend NICs for Training

## Requirement Statement

The backend network **SHALL** support GPU-Direct RDMA on all backend NICs, enabling direct data transfer between remote GPU memories across the network without CPU involvement.

## Rationale

Training collective operations transfer large gradient buffers and model parameters between GPUs across the network. GPU-Direct RDMA eliminates CPU-mediated memory copies, reducing per-transfer latency and freeing CPU resources for data preprocessing and pipeline scheduling. Without GPU-Direct RDMA, the CPU becomes a bottleneck during all-reduce operations where all GPUs transfer data simultaneously. Research shows RDMA over Ethernet reduced fine-tuning duration by 3x compared to CPU-mediated baselines in production training deployments.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GPU-Direct RDMA support | Required on all backend NICs |
| Transport protocol | RoCEv2 (RDMA over Converged Ethernet v2) |
| CPU involvement in data path | Zero for GPU-to-GPU transfers |
| PCIe topology requirement | NIC and GPU on the same PCIe root complex or with peer-to-peer enabled |
| Sustained RDMA throughput | At least 95% of NIC line rate |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates GPU-Direct RDMA transfers between remote GPU memories with zero CPU involvement, achieving at least 95% of NIC line rate during sustained all-reduce operations.
2. **Partial Compliance:** GPU-Direct RDMA is supported but sustained throughput during all-reduce is between 80% and 95% of NIC line rate, or specific PCIe topology constraints limit deployment flexibility.
3. **Non-Compliance:** Backend NICs do not support GPU-Direct RDMA, or all inter-node GPU communication requires CPU-mediated memory copies.

## Dependencies

- REQ-TRN-GPU-001
- REQ-TRN-GPU-004

## References

- IBTA RoCEv2 Specification
- IETF RFC 3168 (ECN for RoCEv2 congestion signaling)
- `research/topics/gpu-collective-operations.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
