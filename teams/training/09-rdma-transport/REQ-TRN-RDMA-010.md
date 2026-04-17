# Requirement: REQ-TRN-RDMA-010

## Title

GPU-Direct RDMA Support

## Requirement Statement

The network **SHALL** support GPU-Direct RDMA, enabling direct data transfer between the NIC and GPU memory without CPU involvement or intermediate host memory copies, with a minimum effective throughput of 380 Gbps per GPU NIC.

## Rationale

Distributed training collective operations transfer gradient data directly between GPU memory across the network. Without GPU-Direct RDMA, each transfer requires two additional memory copies (GPU to host memory, then host memory to NIC), consuming host CPU cycles, adding latency, and reducing effective throughput. At 20,000-GPU scale, CPU-mediated RDMA transfers cannot sustain the bandwidth required for timely gradient synchronization and significantly degrade GPU utilization and job completion time. GPU-Direct RDMA eliminates this bottleneck by allowing the NIC to read from and write to GPU memory directly over PCIe.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GPU-Direct RDMA support | Required on 100% of GPU compute node NICs |
| Minimum effective throughput | 380 Gbps per GPU NIC for GPU-Direct RDMA transfers |
| CPU involvement | Zero host CPU cycles consumed for steady-state RDMA data transfers |
| PCIe topology | NIC and GPU **SHALL** share a PCIe root complex or have peer-to-peer access enabled |
| Memory registration | NIC **SHALL** support registration of GPU memory regions for RDMA access |
| Concurrent GPU-Direct transfers | NIC **SHALL** support simultaneous GPU-Direct RDMA transfers to and from multiple GPUs on the same node |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates GPU-Direct RDMA transfers between NIC and GPU memory at 380 Gbps or higher effective throughput with zero CPU involvement during steady-state operation; NIC and GPU share a PCIe root complex; GPU memory regions are registered for RDMA; simultaneous transfers to multiple GPUs are demonstrated.
2. **Partial Compliance:** Vendor supports GPU-Direct RDMA but effective throughput is below 380 Gbps, or CPU involvement is required for setup but not steady-state transfers, or simultaneous multi-GPU transfers are not supported.
3. **Non-Compliance:** Vendor does not support GPU-Direct RDMA, or all RDMA transfers require intermediate host memory copies.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-007

## References

- InfiniBand Trade Association (RoCEv2 Specification)
- PCIe 5.0/6.0 Specification (Peer-to-Peer Access)
- `research/topics/nic-hardware-offload.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
