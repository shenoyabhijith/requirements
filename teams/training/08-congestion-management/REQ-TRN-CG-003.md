# Requirement: REQ-TRN-CG-003

## Title

Congestion Management for Large-Scale Distributed GPU Workloads

## Requirement Statement

The training fabric **SHALL** implement congestion management mechanisms appropriate for large-scale distributed GPU workloads supporting a minimum of 20,000 GPUs with sustained aggregate bisection bandwidth of 400 Tbps or greater.

## Rationale

Distributed training generates traffic patterns unlike traditional data center workloads — synchronized collective operations create correlated bursts across thousands of flows simultaneously, elephant flows persist for seconds to minutes, and incast ratios can reach 128:1 or higher. Generic congestion management tuned for web-scale or storage workloads will not protect GPU collective operations from throughput collapse. The congestion management stack must be designed, tuned, and validated specifically for these AI traffic characteristics at 20,000-GPU scale.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GPU scale | Minimum 20,000 GPUs at initial deployment |
| Aggregate bisection bandwidth | Minimum 400 Tbps |
| Traffic patterns addressed | Synchronized collective bursts, elephant flows, incast ratios up to 128:1 |
| Mechanism coverage | ECN marking, PFC, transport-level congestion control (DCQCN or equivalent), and buffer management operating as an integrated system |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a congestion management design that addresses synchronized collectives, elephant flows, and high-ratio incast at 20,000-GPU scale with 400 Tbps bisection bandwidth; ECN, PFC, transport congestion control, and buffer management operate as an integrated system with documented interactions.
2. **Partial Compliance:** Vendor provides congestion management mechanisms but they are not validated for AI traffic patterns, or the design does not scale to 20,000 GPUs.
3. **Non-Compliance:** Vendor does not address congestion management for GPU workloads, or relies solely on tail-drop queuing with no ECN, PFC, or transport-level congestion control.

## Dependencies

- None

## References

- IETF RFC 3168 — The Addition of Explicit Congestion Notification (ECN) to IP
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
