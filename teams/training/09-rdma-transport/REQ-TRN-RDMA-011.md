# Requirement: REQ-TRN-RDMA-011

## Title

DCQCN Congestion Control for RDMA Flows

## Requirement Statement

End hosts **SHALL** implement DCQCN (Data Center Quantized Congestion Notification) or an equivalent rate-based congestion control algorithm for RDMA flows, with configurable alpha, rate increase, and rate decrease parameters, and Congestion Notification Packet (CNP) generation within 10 microseconds of receiving an ECN-marked packet.

## Rationale

Without end-to-end congestion control, RoCEv2 traffic relies entirely on PFC pause frames to prevent packet loss, leading to head-of-line blocking and pause storm propagation across the fabric. DCQCN uses ECN marks from switches to drive proportional rate reduction at the sender, preventing queue buildup before PFC is triggered. Configurable parameters (alpha for rate reduction aggressiveness, rate increase timer, and rate decrease factor) allow operators to tune congestion behavior for the specific traffic patterns of distributed training workloads, where large synchronized all-reduce bursts require different tuning than variable inferencing traffic.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Congestion control algorithm | DCQCN or equivalent rate-based algorithm implemented in NIC hardware |
| Hardware implementation | Congestion control **SHALL** execute in NIC hardware/firmware with sub-microsecond reaction to ECN marks |
| Alpha parameter | Configurable; controls rate reduction aggressiveness based on ECN marking frequency |
| Rate increase parameter | Configurable; controls how quickly the sender increases rate after congestion clears |
| Rate decrease parameter | Configurable; controls the magnitude of rate reduction per congestion event |
| CNP generation | Receiver NIC **SHALL** generate Congestion Notification Packets (CNPs) within 10 microseconds of receiving an ECN-marked packet |
| Per-flow rate control | Congestion control **SHALL** operate independently per queue pair (QP) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates DCQCN or equivalent hardware-based congestion control on all GPU compute node NICs; alpha, rate increase, and rate decrease parameters are independently configurable; CNPs are generated within 10 microseconds of ECN-marked packet receipt; per-flow rate control operates independently per queue pair; congestion control reacts to ECN marks in sub-microsecond time.
2. **Partial Compliance:** Vendor supports congestion control but with limited parameter configurability, or CNP generation exceeds 10 microseconds, or congestion control is implemented in software rather than NIC hardware.
3. **Non-Compliance:** Vendor does not implement end-host congestion control for RDMA flows, or relies solely on PFC for lossless transport without rate-based congestion management.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-007
- REQ-TRN-RDMA-008

## References

- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments" (SIGCOMM 2015)
- IETF RFC 3168 — Explicit Congestion Notification
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/lossless-ethernet.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
