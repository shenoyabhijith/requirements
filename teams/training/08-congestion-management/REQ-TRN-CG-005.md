# Requirement: REQ-TRN-CG-005

## Title

Minimum Shared Buffer Capacity at Leaf and Spine Switches

## Requirement Statement

The network infrastructure **SHALL** provide a minimum of 128 MB of shared packet buffer per leaf switch and a minimum of 256 MB of shared packet buffer per spine switch in the backend fabric, to absorb all-reduce incast bursts without triggering PFC pause frames under normal operating conditions.

## Rationale

Training all-reduce collective operations generate synchronized incast bursts where hundreds of GPU compute nodes transmit simultaneously to a small set of destination ports, rapidly filling switch buffers and triggering PFC pause frames when buffer depth is insufficient. Deep shared buffers at leaf and spine tiers absorb these bursts before queue depth reaches the PFC threshold, reducing PFC trigger frequency and preventing pause frame propagation that would stall collective operations across the training cluster. Insufficient buffer depth forces the fabric to rely on PFC as the primary congestion response mechanism rather than ECN-based rate control, increasing the risk of pause storm propagation and degrading effective GPU utilization on every training step.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum shared buffer per leaf switch | 128 MB |
| Minimum shared buffer per spine switch | 256 MB |
| Buffer type | Shared (dynamically allocated across all ports and queues) |
| Scope | 100% of leaf and spine switches in the backend network |
| PFC trigger reduction target | Buffer depth sufficient to absorb 128:1 incast bursts without triggering PFC under normal all-reduce traffic patterns |

## Compliance Criteria

1. **Full Compliance:** Vendor documents the total shared buffer capacity per leaf and spine switch and demonstrates via lab test that a 128:1 all-reduce incast pattern at full line rate does not trigger PFC pause frames on non-congested ports, with buffer occupancy telemetry provided as evidence.
2. **Partial Compliance:** Vendor meets the minimum buffer requirement on leaf switches but not spine switches, or provides the required buffer capacity but configures it as port-dedicated rather than shared, reducing its effectiveness for absorbing asymmetric incast bursts.
3. **Non-Compliance:** Vendor cannot meet the minimum shared buffer thresholds at leaf or spine tiers, or cannot demonstrate via lab test or datasheet that the specified buffer depth is available under production traffic conditions.

## Dependencies

- REQ-TRN-CG-001 (ECN thresholds — buffer depth determines the headroom between Kmax and PFC xOFF; adequate buffers allow higher Kmax settings before PFC triggers)
- REQ-TRN-CG-003 (packet loss threshold — adequate buffer depth is a prerequisite for achieving ≤ 0.001% packet loss under 128:1 incast)

## References

- IEEE 802.1Qbb (Priority-based Flow Control — relationship between buffer depth and PFC trigger thresholds)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
