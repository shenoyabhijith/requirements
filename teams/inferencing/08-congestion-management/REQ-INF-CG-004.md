# Requirement: REQ-INF-CG-004

## Title

Minimum Shared Buffer Capacity at Leaf and Spine Switches for Inference Incast Absorption

## Requirement Statement

The network infrastructure **SHALL** provide a minimum of 64 MB of shared packet buffer per leaf switch and a minimum of 256 MB of shared packet buffer per spine switch in the backend inference fabric, to absorb batched inference response incast bursts without triggering PFC pause frames during normal operating conditions.

## Rationale

Inference batching causes periodic synchronized bursts when GPU decode phases complete simultaneously across tensor-parallel nodes, rapidly filling switch buffers and triggering PFC pause frames when buffer depth is insufficient. Sufficient shared buffer at leaf and spine tiers absorbs these decode-phase bursts before queue depth reaches the PFC threshold, keeping queuing latency low and preventing pause frame propagation that would block frontend inference response delivery. The leaf buffer threshold for inferencing (64 MB) is lower than training (128 MB) because inference incast patterns are less synchronized and lower fan-in than training all-reduce collectives, but insufficient buffer still directly causes TTFT spikes visible to end users.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum shared buffer per leaf switch | 64 MB |
| Minimum shared buffer per spine switch | 256 MB |
| Buffer type | Shared (dynamically allocated across all ports and queues) |
| Scope | 100% of leaf and spine switches in the backend inference fabric |
| PFC trigger reduction target | Buffer depth sufficient to absorb 32:1 inference decode-phase incast bursts without triggering PFC under normal operating conditions |

## Compliance Criteria

1. **Full Compliance:** Vendor documents the total shared buffer capacity per leaf and spine switch and demonstrates via lab test that a 32:1 inference decode-phase incast pattern at full line rate does not trigger PFC pause frames on non-congested ports, with buffer occupancy telemetry provided as evidence.
2. **Partial Compliance:** Vendor meets the minimum buffer requirement on spine switches but not leaf switches, or provides the required buffer capacity but configures it as port-dedicated rather than shared, reducing its effectiveness for absorbing asymmetric inference incast bursts.
3. **Non-Compliance:** Vendor cannot meet the minimum shared buffer thresholds at leaf or spine tiers, or cannot demonstrate via lab test or datasheet that the specified buffer depth is available under production inference traffic conditions.

## Dependencies

- REQ-INF-CG-001 (ECN thresholds — buffer depth determines the headroom between Kmax and PFC xOFF; adequate buffers allow ECN to signal before PFC triggers)
- REQ-INF-CG-003 (p99 queuing latency — adequate buffer depth is a prerequisite for absorbing bursts without queuing latency spikes)

## References

- IEEE 802.1Qbb (Priority-based Flow Control — relationship between buffer depth and PFC trigger thresholds)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
