# Requirement: REQ-TRN-RDMA-001

## Title

Lossless RDMA Transport for Distributed Training Collective Operations

## Requirement Statement

The network infrastructure **SHALL** support lossless RDMA transport across all GPU compute nodes to enable distributed training collective operations (all-reduce, all-gather, reduce-scatter) with zero packet loss under sustained full-bandwidth utilization.

## Rationale

Distributed model training at 150,000+ GPU scale relies on tightly synchronized collective communication operations. Any packet loss during all-reduce or all-gather operations causes retransmissions that stall all participating GPUs, leading to exponential degradation of job completion time. The network must guarantee lossless delivery to maintain GPU utilization above 90% during large-scale training runs.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport protocol | RDMA over Converged Ethernet v2 (RoCEv2) or equivalent |
| Packet loss rate | 0% under normal operating conditions |
| Priority Flow Control (PFC) | SHALL be supported on all GPU-facing ports |
| ECN marking threshold | Configurable per-queue, minimum granularity of 1 KB |
| RDMA bandwidth per GPU NIC | Minimum 400 Gbps line rate |
| Maximum RDMA latency (intra-pod) | Shall not exceed 5 microseconds |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates zero packet loss during sustained all-reduce operations across 1,000+ GPU compute nodes at full line rate, with RDMA latency under 5 microseconds intra-pod.
2. **Partial Compliance:** Vendor achieves zero packet loss at 80%+ of line rate, or RDMA latency under 10 microseconds intra-pod with documented congestion management mechanisms.
3. **Non-Compliance:** Any measurable packet loss during steady-state collective operations, or RDMA latency exceeding 10 microseconds intra-pod.

## Dependencies

- REQ-TRN-CG-001 (Congestion Management for Training Traffic)
- REQ-TRN-QOS-001 (Quality of Service for Training Priorities)
- REQ-TRN-SF-001 (Switching Fabric Requirements for Training)

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 3168 (Explicit Congestion Notification)
- InfiniBand Trade Association — RoCEv2 Specification
- OCP Future Technologies — AI Networking Requirements

---

*Author: [Student Name]*
*Team: Training*
*Date Created: 2026-03-08*
*Last Updated: 2026-03-08*
*Status: Draft*
