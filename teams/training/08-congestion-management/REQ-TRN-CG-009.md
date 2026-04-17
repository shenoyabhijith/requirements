# Requirement: REQ-TRN-CG-009

## Title

Lossless Transport Support for RDMA Training Traffic

## Requirement Statement

Where RDMA-based transport is used for training, the network **SHALL** support the required lossless or controlled-loss behavior with zero packet loss under normal operating conditions and packet loss not exceeding 0.001% under congestion events.

## Rationale

RoCEv2 performance degrades catastrophically with even minimal packet loss — studies show that 0.1% loss can reduce RDMA throughput to near zero. The lossless transport stack (PFC + ECN + DCQCN) must work as an integrated system to prevent loss under normal conditions and bound it tightly during congestion. This requirement establishes the loss threshold that the entire congestion management system must collectively achieve.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Packet loss under normal conditions | Zero (0%) on RDMA traffic class |
| Packet loss under congestion | Not exceeding 0.001% on RDMA traffic class |
| Lossless mechanism | PFC (IEEE 802.1Qbb) enabled on RDMA traffic class |
| Congestion signaling | ECN (RFC 3168) marking on RDMA traffic class |
| Transport response | DCQCN or equivalent rate-based congestion control on all GPU NICs |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates zero packet loss on RDMA traffic under normal conditions and loss not exceeding 0.001% under congestion; PFC, ECN, and DCQCN are deployed as an integrated system on the RDMA traffic class.
2. **Partial Compliance:** Packet loss exceeds 0.001% but remains below 0.01% under congestion, or the lossless stack is partially deployed (e.g., PFC without ECN).
3. **Non-Compliance:** RDMA traffic experiences measurable packet loss under normal conditions, or no lossless transport mechanism is deployed.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-CG-005
- REQ-TRN-RDMA-007

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
