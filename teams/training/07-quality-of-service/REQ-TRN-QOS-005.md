# Requirement: REQ-TRN-QOS-005

## Title

Priority Treatment for Loss-Sensitive Training Flows

## Requirement Statement

Critical training communication flows **SHALL** receive forwarding treatment consistent with their sensitivity to loss, jitter, and latency variation, with RDMA collective traffic receiving lossless treatment and CNP traffic receiving strict-priority scheduling.

## Rationale

Not all training traffic has the same sensitivity profile. RDMA collective operations cannot tolerate any packet loss — even 0.1% loss collapses throughput. CNP (Congestion Notification Packets) must be delivered with minimal delay to drive DCQCN rate adjustment before queues overflow. Storage checkpoint traffic tolerates some delay but not sustained loss. Management traffic is best-effort. The QoS design must match forwarding treatment to each class's sensitivity profile rather than applying a one-size-fits-all policy.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA collective traffic | Lossless queue with PFC enabled and ECN enabled; DSCP 26 (AF31) |
| CNP traffic | Strict-priority scheduling; DSCP 48 (CS6); loss-tolerant but latency-critical |
| Storage traffic | Separate queue; loss-sensitive but latency-tolerant; ECN enabled, PFC disabled |
| Management/telemetry traffic | Best-effort queue; loss-tolerant and latency-tolerant |
| Scheduling discipline | Strict priority for CNP; DWRR for remaining classes with documented weights |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** RDMA traffic receives lossless treatment with PFC and ECN; CNP traffic receives strict-priority scheduling; storage and management traffic have separate queues with appropriate treatment; scheduling discipline and weights are documented.
2. **Partial Compliance:** Priority treatment is implemented but CNP is not strict-priority, or storage traffic shares a queue with management traffic.
3. **Non-Compliance:** All traffic classes receive identical forwarding treatment, or RDMA traffic is not in a lossless queue.

## Dependencies

- REQ-TRN-QOS-001
- REQ-TRN-QOS-004

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
