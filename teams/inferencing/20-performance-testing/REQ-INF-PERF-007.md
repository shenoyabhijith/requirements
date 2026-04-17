# Requirement: REQ-INF-PERF-007

## Title

Zero Packet Loss Under Incast Acceptance Test

## Requirement Statement

The backend network fabric SHALL demonstrate packet loss not exceeding 0.001% under a 32:1 incast traffic pattern with Priority-based Flow Control (PFC) and Explicit Congestion Notification (ECN) enabled.

## Rationale

Inference serving with model parallelism generates incast patterns when multiple GPU compute nodes simultaneously transmit activations or KV-cache data to a single destination. Packet loss in these patterns triggers RDMA retransmissions that increase tail latency and degrade time to first token. A 32:1 incast ratio represents a realistic worst-case for inferencing token-generation batches, and the 0.001% loss threshold is derived from research demonstrating that RDMA throughput can collapse near zero at 0.1% loss. Validating under both PFC and ECN active confirms that the complete lossless transport stack — not just individual mechanisms — meets the acceptance standard.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum packet loss rate | 0.001% |
| Incast ratio | 32:1 (32 senders to 1 receiver) |
| Required flow control mechanisms | PFC (IEEE 802.1Qbb) and ECN (IETF RFC 3168) active |
| Test duration | Minimum 60 seconds of sustained incast load |
| Measurement scope | Backend network fabric (GPU compute node to GPU compute node) |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates packet loss ≤ 0.001% under a 32:1 incast pattern sustained for ≥ 60 seconds with PFC and ECN active, with packet counter logs and traffic generator configuration documented.
2. **Partial Compliance:** Vendor demonstrates ≤ 0.001% loss at lower incast ratios (e.g., 8:1 or 16:1) with PFC and ECN active, but cannot demonstrate compliance at 32:1; or achieves ≤ 0.01% loss at 32:1.
3. **Non-Compliance:** Vendor cannot provide incast packet loss test results with PFC and ECN active, or results show packet loss exceeding 0.01% under 32:1 incast.

## Dependencies

- REQ-INF-PERF-001

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- Microsoft "RDMA over Commodity Ethernet at Scale" (SIGCOMM 2016) (packet loss impact on RDMA throughput)
- `research/topics/lossless-ethernet.md`
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
