# Requirement: REQ-TRN-RDMA-003

## Title

ECN Threshold and Congestion Behavior Validation Under Contention

## Requirement Statement

ECN marking thresholds and congestion control behavior **SHALL** be validated under contention scenarios that produce sustained queue buildup across a minimum of 10% of fabric links simultaneously.

## Rationale

ECN thresholds configured in isolation or validated with single-flow tests may behave differently under realistic multi-flow contention where multiple elephant flows compete for shared queue resources. Thresholds set too low cause premature rate reduction that underutilizes link capacity; thresholds set too high allow queue buildup that triggers PFC pauses and head-of-line blocking. Validating ECN behavior under realistic contention ensures that the congestion control loop operates within its designed operating range and that RDMA throughput remains stable when multiple flows compete.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Contention scenario | Minimum 10% of fabric links experiencing sustained queue buildup from competing flows simultaneously |
| Flow count per contended link | Minimum 8 concurrent RDMA flows per link |
| ECN marking rate measurement | ECN-marked packet rate measured per-queue and per-port during contention |
| Congestion response verification | End-host congestion control (DCQCN or equivalent) reduces sending rate within 1 millisecond of receiving ECN feedback |
| Throughput stability | Aggregate throughput across contended links SHALL NOT drop below 90% of non-contended baseline during sustained contention |
| PFC trigger avoidance | ECN-based congestion control SHALL prevent PFC pause frames from being generated under the test contention scenario |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor validates ECN thresholds under contention with at least 10% of fabric links congested and 8+ concurrent flows per link; congestion control responds within 1 millisecond of ECN feedback; aggregate throughput remains at or above 90% of baseline; PFC pause frames are not triggered by the contention scenario; per-queue and per-port ECN marking rates are documented.
2. **Partial Compliance:** Vendor validates ECN behavior but with fewer contended links or flows than specified, or throughput drops below 90%, or PFC pauses are triggered during the test.
3. **Non-Compliance:** Vendor does not validate ECN thresholds under contention, or ECN validation is performed with single-flow tests only.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-002

## References

- IETF RFC 3168 — The Addition of Explicit Congestion Notification (ECN) to IP
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
