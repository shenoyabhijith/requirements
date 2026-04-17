# Requirement: REQ-INF-GPU-010

## Title

Backend NIC Hardware Offload for RDMA and Congestion Control

## Requirement Statement

The backend NICs **SHALL** provide hardware offload for RoCEv2 transport processing, DCQCN congestion control, and adaptive routing, executing all three functions in NIC hardware without host CPU involvement.

## Rationale

At 20,000 GPU scale with 400-800 Gbps per NIC, software-based RDMA transport processing and congestion control cannot keep pace with line-rate traffic without consuming host CPU cycles needed for inference preprocessing and scheduling. Hardware-offloaded RoCEv2 eliminates CPU overhead for reliable transport, while hardware DCQCN ensures sub-microsecond reaction to ECN congestion signals. Hardware adaptive routing enables the NIC to select optimal paths based on real-time congestion information, further reducing tail latency for inference traffic.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RoCEv2 transport offload | Full hardware offload (connection setup, data transfer, completion) |
| DCQCN offload | Hardware rate adjustment in response to ECN marks |
| Adaptive routing offload | Hardware path selection based on congestion signals |
| CPU utilization for RDMA operations | Zero for steady-state data transfers |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates hardware offload for RoCEv2, DCQCN, and adaptive routing on all backend NICs, with zero host CPU utilization for steady-state RDMA data transfers at line rate.
2. **Partial Compliance:** RoCEv2 and DCQCN are hardware-offloaded but adaptive routing requires software assistance, or hardware offload is demonstrated but CPU utilization exceeds zero for connection management during high connection-count scenarios.
3. **Non-Compliance:** RDMA transport or DCQCN congestion control requires host CPU involvement for steady-state data transfers, or the NIC does not support hardware-offloaded congestion control.

## Dependencies

- REQ-INF-GPU-005
- REQ-INF-GPU-008

## References

- IBTA RoCEv2 Specification
- IETF RFC 3168 (Explicit Congestion Notification)
- OCP ESUN v1.0 (Ethernet for Scale-Up Networking)
- Ultra Ethernet Consortium (UEC) 1.0
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
