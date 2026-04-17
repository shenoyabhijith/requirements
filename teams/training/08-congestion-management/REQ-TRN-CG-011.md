# Requirement: REQ-TRN-CG-011

## Title

Buffer and Queue Threshold Sizing for Workload Characteristics

## Requirement Statement

Buffer allocations, queue policies, and congestion thresholds **SHALL** be sized according to workload behavior, link speeds, and burst characteristics, with buffer headroom calculated for the maximum cable length and line rate of each link.

## Rationale

Buffer sizing is not one-size-fits-all — a leaf switch with 400G server-facing ports and 400G uplinks has different headroom requirements than a spine switch with 400G downlinks. PFC headroom must account for round-trip propagation delay at maximum cable length plus the time to drain in-flight data after a pause is received. ECN thresholds must be set relative to the buffer pool size and expected queue occupancy patterns. Under-buffering causes unnecessary PFC pauses or drops; over-buffering increases latency by allowing excessive queue buildup before ECN triggers rate reduction.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC headroom calculation | Based on maximum cable length, link speed, and worst-case round-trip time including serialization delay |
| ECN threshold range | Kmin and Kmax set relative to available buffer per queue, not as absolute values; Kmin at 10-30% of queue buffer, Kmax at 30-60% |
| Buffer allocation method | Dynamic or static allocation documented with justification per device role (leaf, spine, super-spine) |
| Burst absorption | Minimum 100 microseconds of line-rate burst absorption per queue without triggering PFC |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor documents buffer allocation per device role; PFC headroom is calculated for maximum cable length and link rate; ECN thresholds are set relative to available buffer; burst absorption capacity of at least 100 microseconds per queue is verified; over-buffering and under-buffering risks are addressed.
2. **Partial Compliance:** Buffer allocations are documented but PFC headroom is not calculated for maximum cable length, or ECN thresholds are set as absolute values without reference to buffer size.
3. **Non-Compliance:** Buffer allocations are not documented, or default vendor settings are used without workload-specific tuning.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-CG-003

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/lossless-ethernet.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
