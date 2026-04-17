# Requirement: REQ-TRN-GPU-010

## Title

Backend NIC Hardware Offload for RDMA and Congestion Control with UEC Readiness

## Requirement Statement

The backend NICs **SHALL** provide hardware offload for RoCEv2 transport processing, DCQCN congestion control, and adaptive routing, and **SHOULD** support Ultra Ethernet Consortium (UEC) transport as it becomes available.

## Rationale

Training workloads at 400-800 Gbps per NIC demand hardware-offloaded transport to maintain line-rate throughput during all-reduce operations without consuming host CPU cycles. Software-based RDMA processing and congestion control cannot react quickly enough to prevent PFC pauses during synchronized incast bursts from training collectives. Hardware DCQCN ensures sub-microsecond rate adjustment in response to ECN marks, and hardware adaptive routing selects optimal paths to avoid congestion hot spots. UEC transport is an emerging standard purpose-built for AI/HPC Ethernet that may supersede RoCEv2+DCQCN within 1-2 years; NIC readiness for UEC protects the investment.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RoCEv2 transport offload | Full hardware offload |
| DCQCN offload | Hardware rate adjustment in response to ECN marks |
| Adaptive routing offload | Hardware path selection based on congestion signals |
| UEC transport readiness | Firmware-upgradable to UEC 1.0 or later |
| CPU utilization for RDMA operations | Zero for steady-state data transfers |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates hardware offload for RoCEv2, DCQCN, and adaptive routing with zero CPU utilization for steady-state transfers, and provides a documented roadmap or current support for UEC transport.
2. **Partial Compliance:** RoCEv2 and DCQCN are hardware-offloaded but adaptive routing requires software assistance, or UEC transport roadmap is not available.
3. **Non-Compliance:** RDMA transport or DCQCN congestion control requires host CPU involvement for steady-state data transfers.

## Dependencies

- REQ-TRN-GPU-006
- REQ-TRN-GPU-009

## References

- IBTA RoCEv2 Specification
- IETF RFC 3168 (Explicit Congestion Notification)
- OCP ESUN v1.0 (Ethernet for Scale-Up Networking)
- Ultra Ethernet Consortium (UEC) Specification 1.0
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
