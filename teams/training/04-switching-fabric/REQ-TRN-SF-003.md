# Requirement: REQ-TRN-SF-003

## Title

Maximum Packet Loss Under Incast for Training Switching Fabric

## Requirement Statement

The switching fabric **SHALL** achieve a packet loss rate not exceeding 0.001% under incast ratios of up to 128:1 during all-reduce training operations with PFC and ECN enabled.

## Rationale

Training collective operations generate synchronized incast where thousands of flows converge on egress ports simultaneously during gradient synchronization barriers. Research shows that 0.001% packet loss reduces training throughput by 10-30%, and at 0.1% loss, GPU compute utilization drops by 13% or more. A single dropped packet during an all-reduce can stall gradient synchronization across the entire job. The 128:1 incast ratio represents a standard validation condition aligned with GPU pod sizes and worst-case all-reduce barrier patterns.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Training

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

1. **Full Compliance:** Vendor demonstrates packet loss rate of 0.001% or less under 128:1 incast ratio with PFC and ECN enabled, sustained for at least 60 seconds using 9000-byte frames during simulated all-reduce traffic patterns.
2. **Partial Compliance:** Packet loss rate is between 0.001% and 0.01% under the specified test conditions, or the fabric meets the loss target at 64:1 incast but not at 128:1.
3. **Non-Compliance:** Packet loss rate exceeds 0.01% under 128:1 incast during all-reduce traffic, or the fabric cannot sustain lossless operation under collective-operation incast conditions.

## Dependencies

- REQ-TRN-SF-001
- REQ-TRN-SF-002

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/switching-fabric-performance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
