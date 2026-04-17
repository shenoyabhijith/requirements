# Requirement: REQ-TRN-PERF-007

## Title

Zero Packet Loss Under Training Incast Acceptance Test

## Requirement Statement

The backend network fabric SHALL demonstrate packet loss not exceeding 0.001% under a 128:1 incast traffic pattern with Priority-based Flow Control (PFC) and Explicit Congestion Notification (ECN) enabled.

## Rationale

Distributed training generates highly synchronized incast patterns during all-reduce barriers when every GPU compute node simultaneously transmits gradients toward a set of aggregation points. At 20,000 GPU scale, incast ratios of 128:1 or higher occur naturally during collective operations. Packet loss in these patterns triggers RDMA retransmissions that stall the entire training job — one slow GPU holds all others at the synchronization barrier. The 0.001% threshold is derived from research showing RDMA throughput can collapse near zero at 0.1% loss; the 128:1 incast ratio is the standard test condition cited in AI fabric performance research for training workloads.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum packet loss rate | 0.001% |
| Incast ratio | 128:1 (128 senders to 1 receiver) |
| Required flow control mechanisms | PFC (IEEE 802.1Qbb) and ECN (IETF RFC 3168) active |
| Test duration | Minimum 60 seconds of sustained incast load |
| Measurement scope | Backend network fabric (GPU compute node to GPU compute node) |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates packet loss ≤ 0.001% under a 128:1 incast pattern sustained for ≥ 60 seconds with PFC and ECN active, with packet counter logs and traffic generator configuration documented.
2. **Partial Compliance:** Vendor demonstrates ≤ 0.001% loss at lower incast ratios (e.g., 32:1 or 64:1) with PFC and ECN active, but cannot demonstrate compliance at 128:1; or achieves ≤ 0.01% loss at 128:1.
3. **Non-Compliance:** Vendor cannot provide incast packet loss test results with PFC and ECN active at 128:1, or results show packet loss exceeding 0.01% under 128:1 incast.

## Dependencies

- REQ-TRN-PERF-001

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- Microsoft "RDMA over Commodity Ethernet at Scale" (SIGCOMM 2016) (packet loss impact on RDMA throughput)
- `research/topics/lossless-ethernet.md`
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
