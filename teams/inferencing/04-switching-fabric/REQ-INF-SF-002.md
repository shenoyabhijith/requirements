# Requirement: REQ-INF-SF-002

## Title

Minimum Shared Packet Buffer Depth for Inferencing Switching Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum shared packet buffer of 64 MB on each leaf switch and 256 MB on each spine switch to absorb traffic bursts from inferencing workloads without triggering excessive flow-control pauses.

## Rationale

Batched inference requests create periodic incast patterns where multiple GPU compute nodes respond simultaneously to a scheduling event, causing many flows to converge on a single egress port. Insufficient buffer depth triggers Priority-based Flow Control pauses that propagate congestion across the fabric, increasing tail latency and reducing tokens-per-second throughput. Research indicates that shallow-buffered switches can degrade cluster throughput by 20-40% under incast conditions typical of AI workloads.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum shared buffer per leaf switch | 64 MB |
| Recommended shared buffer per leaf switch | 128 MB or greater |
| Minimum shared buffer per spine switch | 256 MB |
| Recommended shared buffer per spine switch | 500 MB or greater |
| Buffer allocation model | Shared memory architecture with dynamic allocation across ports |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates leaf switches with at least 64 MB shared buffer and spine switches with at least 256 MB shared buffer, using a shared memory architecture that dynamically allocates buffer across all ports.
2. **Partial Compliance:** Leaf switches meet the 64 MB minimum but spine switches provide between 128 MB and 256 MB of shared buffer, or buffer architecture uses per-port dedicated allocation rather than fully shared.
3. **Non-Compliance:** Leaf switch shared buffer falls below 64 MB, or spine switch shared buffer falls below 128 MB, or the switch architecture does not support shared buffer pools.

## Dependencies

- REQ-INF-SF-001

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- `research/topics/switching-fabric-performance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
