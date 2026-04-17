# Requirement: REQ-TRN-GPU-009

## Title

Lossless Ethernet on Backend GPU Interconnect for Training

## Requirement Statement

The backend GPU interconnect fabric **SHALL** implement lossless Ethernet transport with Priority-based Flow Control, Explicit Congestion Notification, and DCQCN congestion control enabled end-to-end on all backend links, achieving a packet loss rate not exceeding 0.001% under 128:1 incast conditions during training collective operations.

## Rationale

Training collective operations amplify the cost of any packet loss across the entire GPU fleet. A single dropped packet during an all-reduce can stall gradient synchronization across thousands of GPUs, and research shows that 0.001% packet loss reduces training throughput by 10-30%. The three-mechanism lossless stack — PFC as backstop, ECN for proactive signaling, and DCQCN for rate control — must operate together end-to-end. PFC alone causes pause storms under heavy incast; ECN alone allows drops before rate adjustment; DCQCN requires both signals. RoCEv2 traffic must be assigned a dedicated priority queue with appropriate DSCP marking to isolate it from other traffic classes.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC (IEEE 802.1Qbb) | Enabled on dedicated RDMA traffic class on all backend ports |
| ECN (IETF RFC 3168) | Enabled with configurable marking thresholds (Kmin 500 KB - 1 MB for training) |
| Congestion control algorithm | DCQCN or equivalent rate-based congestion control |
| Maximum packet loss under 128:1 incast | 0.001% |
| RoCEv2 traffic DSCP mapping | DSCP 24, dedicated priority queue with at least 50% bandwidth allocation |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates PFC, ECN, and DCQCN enabled end-to-end on all backend links with packet loss not exceeding 0.001% under 128:1 incast during simulated all-reduce traffic, with configurable ECN marking thresholds and dedicated RDMA priority queues.
2. **Partial Compliance:** All three mechanisms are enabled but packet loss is between 0.001% and 0.01% under 128:1 incast during all-reduce, or ECN thresholds are not user-configurable.
3. **Non-Compliance:** Any of the three mechanisms (PFC, ECN, DCQCN) is not supported or not enabled end-to-end, or packet loss exceeds 0.01% under incast conditions during training collectives.

## Dependencies

- REQ-TRN-GPU-001
- REQ-TRN-GPU-006

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
