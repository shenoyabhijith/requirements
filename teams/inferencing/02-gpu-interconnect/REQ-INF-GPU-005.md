# Requirement: REQ-INF-GPU-005

## Title

GPU-Direct RDMA Support on Backend NICs for Inferencing

## Requirement Statement

The backend network **SHALL** support GPU-Direct RDMA on all backend NICs, enabling direct data transfer between GPU memory and the network interface without CPU involvement.

## Rationale

GPU-Direct RDMA eliminates CPU-mediated data copies between GPU memory and the NIC, reducing latency and freeing CPU resources for inference scheduling and preprocessing. Without GPU-Direct RDMA, inter-node communication for model-parallel inference requires data to be copied from GPU memory to host memory and then to the NIC, adding microseconds of latency per transfer and consuming CPU bandwidth. At 20,000 GPU scale with thousands of concurrent inference requests, CPU-mediated transfers become a bottleneck that increases time to first token and reduces overall inference throughput.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GPU-Direct RDMA support | Required on all backend NICs |
| Transport protocol | RoCEv2 (RDMA over Converged Ethernet v2) |
| CPU involvement in data path | Zero for GPU-to-GPU transfers |
| PCIe topology requirement | NIC and GPU on the same PCIe root complex or with peer-to-peer enabled |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates GPU-Direct RDMA transfers between remote GPU memories across the network without CPU involvement, verified with RDMA bandwidth and latency benchmarks showing NIC-to-GPU direct path utilization.
2. **Partial Compliance:** GPU-Direct RDMA is supported but requires specific PCIe topology constraints that limit deployment flexibility, or achieves less than 90% of theoretical line-rate throughput for GPU-to-GPU RDMA transfers.
3. **Non-Compliance:** Backend NICs do not support GPU-Direct RDMA, or all inter-node GPU communication requires CPU-mediated memory copies.

## Dependencies

- REQ-INF-GPU-001
- REQ-INF-GPU-004

## References

- IBTA RoCEv2 Specification
- IETF RFC 3168 (ECN for RoCEv2 congestion signaling)
- `research/topics/gpu-collective-operations.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
