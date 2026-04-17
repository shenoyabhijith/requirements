# Requirement: REQ-INF-GPU-008

## Title

Lossless Ethernet on Backend GPU Interconnect for Inferencing

## Requirement Statement

The backend GPU interconnect fabric **SHALL** implement lossless Ethernet transport with Priority-based Flow Control, Explicit Congestion Notification, and DCQCN congestion control enabled end-to-end on all backend links, achieving a packet loss rate not exceeding 0.001% under 128:1 incast conditions.

## Rationale

RDMA transport used for GPU-to-GPU communication is extremely sensitive to packet loss. Even 0.001% packet loss can reduce GPU utilization by 10-30% due to the amplified cost of RDMA retransmissions across distributed inference pipelines. The three-mechanism lossless stack — PFC as the last-resort backstop, ECN for proactive congestion signaling, and DCQCN for end-to-end rate control — must operate together end-to-end across all backend switches and NICs. Deploying any single mechanism in isolation is insufficient: PFC without ECN causes pause storms, ECN without PFC allows drops, and DCQCN requires both signals to function correctly.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC (IEEE 802.1Qbb) | Enabled on dedicated RDMA traffic class on all backend ports |
| ECN (IETF RFC 3168) | Enabled with configurable marking thresholds |
| Congestion control algorithm | DCQCN or equivalent rate-based congestion control |
| Maximum packet loss under 128:1 incast | 0.001% |
| RoCEv2 traffic DSCP mapping | DSCP 24, dedicated priority queue |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates PFC, ECN, and DCQCN enabled end-to-end on all backend links with packet loss not exceeding 0.001% under 128:1 incast, with configurable ECN marking thresholds and dedicated priority queues for RDMA traffic.
2. **Partial Compliance:** All three mechanisms are enabled but packet loss is between 0.001% and 0.01% under 128:1 incast, or ECN thresholds are not user-configurable.
3. **Non-Compliance:** Any of the three mechanisms (PFC, ECN, DCQCN) is not supported or not enabled end-to-end, or packet loss exceeds 0.01% under incast conditions.

## Dependencies

- REQ-INF-GPU-001
- REQ-INF-GPU-005

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
