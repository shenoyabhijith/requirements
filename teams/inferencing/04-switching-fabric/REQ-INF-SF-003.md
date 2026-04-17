# Requirement: REQ-INF-SF-003

## Title

Cut-Through Switching Latency for Inferencing Fabric

## Requirement Statement

The switching fabric **SHALL** support cut-through forwarding on all data-plane ports with a maximum port-to-port switching latency of 800 nanoseconds per hop under 50% sustained load with 9000-byte frames.

## Rationale

Inferencing workloads are latency-sensitive, and per-hop switching latency accumulates across the multi-hop Clos fabric. Cut-through forwarding reduces per-hop latency to 250-800 nanoseconds compared to 10-18 microseconds for store-and-forward with jumbo frames. Across a typical 3-4 hop path, cut-through saves 30-70 microseconds end-to-end, directly reducing time to first token and improving tail latency predictability for inference serving. Current-generation switching ASICs achieve 250-800 nanoseconds in cut-through mode, making 800 nanoseconds an achievable requirement.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum port-to-port latency (cut-through) | 800 nanoseconds |
| Measurement load condition | 50% of line rate, sustained |
| Measurement frame size | 9000 bytes (jumbo frames) |
| End-to-end fabric latency (3-hop path) | Shall not exceed 2.4 microseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates cut-through forwarding on all data-plane ports with measured port-to-port latency not exceeding 800 nanoseconds under 50% sustained load using 9000-byte frames.
2. **Partial Compliance:** Port-to-port latency exceeds 800 nanoseconds but does not exceed 1.2 microseconds under the specified test conditions, or cut-through is supported but not on all port speeds.
3. **Non-Compliance:** Switching fabric does not support cut-through forwarding, or port-to-port latency exceeds 1.2 microseconds under the specified test conditions.

## Dependencies

- REQ-INF-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
