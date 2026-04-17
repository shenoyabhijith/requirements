# Requirement: REQ-INF-SF-004

## Title

Maximum Packet Loss Under Incast for Inferencing Switching Fabric

## Requirement Statement

The switching fabric **SHALL** achieve a packet loss rate not exceeding 0.001% under incast ratios of up to 128:1 during steady-state inferencing operation with PFC and ECN enabled.

## Rationale

Batched inference creates incast traffic patterns where multiple GPU compute nodes respond simultaneously to scheduling events. Even 0.001% packet loss in an RDMA-based fabric can reduce GPU utilization by 10-30% due to the amplified cost of retransmissions across distributed inference pipelines. At 0.1% loss, GPU compute utilization can drop by 13% or more. The 128:1 incast ratio represents a standard test condition aligned with GPU pod sizes and is representative of worst-case inference batching patterns.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum packet loss rate | 0.001% |
| Incast ratio test condition | 128:1 |
| Test traffic type | RoCEv2 with PFC and ECN enabled |
| Test duration | Sustained for at least 60 seconds |
| Frame size | 9000 bytes (jumbo frames) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates packet loss rate of 0.001% or less under 128:1 incast ratio with PFC and ECN enabled, sustained for at least 60 seconds using 9000-byte frames.
2. **Partial Compliance:** Packet loss rate is between 0.001% and 0.01% under the specified test conditions, or the fabric meets the loss target at lower incast ratios (64:1) but not at 128:1.
3. **Non-Compliance:** Packet loss rate exceeds 0.01% under 128:1 incast, or the fabric cannot sustain lossless operation under incast conditions representative of inference batching.

## Dependencies

- REQ-INF-SF-001
- REQ-INF-SF-002

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/switching-fabric-performance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
