# Requirement: REQ-TRN-SF-004

## Title

Cut-Through Switching Latency for Training Fabric

## Requirement Statement

The switching fabric **SHALL** support cut-through forwarding on all data-plane ports with a maximum port-to-port switching latency of 800 nanoseconds per hop under 80% sustained load with 9000-byte frames.

## Rationale

Training collective operations are sensitive to per-hop latency because it accumulates across the multi-hop Clos fabric and adds directly to all-reduce barrier synchronization time. Cut-through forwarding achieves 250-800 nanoseconds per hop compared to 10-18 microseconds for store-and-forward with jumbo frames. Across a 3-4 hop fabric, this difference amounts to 30-70 microseconds, which at 20,000 GPU scale and thousands of iterations per training job has a cumulative impact on job completion time. The 80% load condition reflects sustained training traffic rather than burst patterns.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum port-to-port latency (cut-through) | 800 nanoseconds |
| Measurement load condition | 80% of line rate, sustained |
| Measurement frame size | 9000 bytes (jumbo frames) |
| End-to-end fabric latency (3-hop path) | Shall not exceed 2.4 microseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates cut-through forwarding on all data-plane ports with measured port-to-port latency not exceeding 800 nanoseconds under 80% sustained load using 9000-byte frames.
2. **Partial Compliance:** Port-to-port latency exceeds 800 nanoseconds but does not exceed 1.2 microseconds under the specified test conditions, or cut-through is supported on all ports but latency increases under sustained all-reduce traffic patterns.
3. **Non-Compliance:** Switching fabric does not support cut-through forwarding, or port-to-port latency exceeds 1.2 microseconds under the specified test conditions.

## Dependencies

- REQ-TRN-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
