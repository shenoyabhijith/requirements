# Requirement: REQ-TRN-CG-003

## Title

Maximum Packet Loss Rate Under All-Reduce Incast Conditions

## Requirement Statement

The backend network infrastructure **SHALL** sustain a packet loss rate of no more than 0.001% on RDMA collective traffic queues under a 128:1 incast load pattern with PFC and ECN enabled on all backend switch ports, measured over a continuous test duration of 60 seconds at full line rate.

## Rationale

RDMA transport is disproportionately sensitive to packet loss compared to TCP — at 0.1% loss, RDMA throughput in distributed collectives can collapse to near-zero because a single dropped packet stalls retransmission across all GPU compute nodes participating in the all-reduce operation. The ≤ 0.001% threshold under 128:1 incast provides a testable, measurable guarantee that the combined PFC, ECN, and DCQCN lossless stack is functioning correctly end-to-end, and ensures that gradient synchronization throughput and job completion time are not degraded by transport-layer packet loss during training.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum packet loss rate | ≤ 0.001% of RDMA collective traffic under test conditions |
| Incast fan-in ratio | 128:1 (128 senders to 1 receiver port) |
| Test load | Full line rate on all participating ports |
| Test duration | 60 seconds continuous |
| Required mechanisms | PFC and ECN enabled on all backend switch ports during test |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test that the backend fabric sustains ≤ 0.001% packet loss on RDMA collective traffic queues under a 128:1 incast pattern at full line rate for 60 seconds continuous, with PFC and ECN enabled, and provides packet loss counters from all switch ports as evidence.
2. **Partial Compliance:** Vendor achieves ≤ 0.001% packet loss under lower incast ratios (e.g., 32:1 or 64:1) but cannot demonstrate compliance at 128:1, or achieves the threshold only at reduced line rates below 100% of port capacity.
3. **Non-Compliance:** Vendor cannot demonstrate ≤ 0.001% packet loss under 128:1 incast at full line rate, or does not support the measurement of per-queue packet loss counters needed to verify compliance.

## Dependencies

- REQ-TRN-QOS-002 (PFC scope — PFC must be enabled on the RDMA priority for this test condition)
- REQ-TRN-CG-001 (ECN thresholds — ECN must be enabled and tuned for the test to reflect production conditions)
- REQ-TRN-CG-002 (PFC watchdog — watchdog must be active during test to prevent pause storms from masking loss)

## References

- IETF RFC 3168 (Explicit Congestion Notification)
- IEEE 802.1Qbb (Priority-based Flow Control)
- Microsoft, "RDMA over Commodity Ethernet at Scale," ACM SIGCOMM 2016 — packet loss impact analysis (0.1% loss → near-zero RDMA throughput)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments," ACM SIGCOMM 2015
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
