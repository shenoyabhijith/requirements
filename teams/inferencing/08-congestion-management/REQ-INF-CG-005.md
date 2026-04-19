# Requirement: REQ-INF-CG-005

## Title

Head-of-Line Blocking Isolation Between RDMA and Frontend Inference Request Traffic

## Requirement Statement

The network infrastructure **SHALL** prevent congestion on the RDMA model-parallel inference traffic queue from causing head-of-line blocking on the frontend user-request traffic class, ensuring that RDMA incast events do not delay frontend inference request or response packets by more than 10 microseconds beyond baseline forwarding latency on any shared switch port.

## Rationale

On switch ports shared between RDMA model-parallel inference traffic and the frontend user-request traffic class, RDMA incast bursts generated during tensor-parallel decode phases can fill shared queues and block frontend packet forwarding, causing time-to-first-token (TTFT) spikes that are invisible to backend congestion monitors but directly experienced by end users. Unlike training workloads where all traffic is backend RDMA, inference fabrics carry simultaneous user-facing HTTP/API request traffic and RDMA model-parallel traffic on overlapping switch ports, making explicit head-of-line blocking isolation a requirement rather than a best practice. Without this isolation, a single RDMA incast event during a decode phase can delay hundreds of concurrent user requests, collapsing p99 TTFT even when GPU compute is healthy and uncongested.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum additional queuing delay on frontend traffic due to RDMA congestion | ≤ 10 microseconds beyond baseline forwarding latency |
| Isolation mechanism | Separate hardware queues for RDMA and frontend traffic classes (no shared queue) |
| Scope of enforcement | 100% of switch ports that carry both RDMA model-parallel and frontend user-request traffic |
| Test incast ratio | 32:1 RDMA incast at full line rate |
| Baseline forwarding latency | Measured on unloaded port; head-of-line delay is the delta above this baseline |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test that injecting a 32:1 RDMA incast burst at full line rate on shared ports does not increase frontend request packet latency by more than 10 microseconds above baseline, with per-class latency measurements from hardware timestamping or external test equipment as evidence.
2. **Partial Compliance:** Vendor provides hardware queue isolation between RDMA and frontend traffic but cannot demonstrate the ≤ 10 microsecond head-of-line delay bound under 32:1 incast, or isolation is enforced only on a subset of shared ports rather than 100%.
3. **Non-Compliance:** Vendor does not provide hardware queue isolation between RDMA and frontend traffic classes, or frontend request packets experience measurable queuing delay caused by RDMA incast events on shared switch ports.

## Dependencies

- None

## References

- IEEE 802.1Qaz (Enhanced Transmission Selection — strict priority and weighted scheduling for traffic class isolation)
- IEEE 802.1Qbb (Priority-based Flow Control — interaction between PFC-enabled RDMA queues and lossy frontend queues)
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
