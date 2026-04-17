# Requirement: REQ-TRN-SL-035

## Title

Hotspot Prevention Under Synchronized High-Utilization Workloads

## Requirement Statement

The design **SHALL** support synchronized high-utilization workloads without creating persistent hotspots in specific spine paths or leaf groups.

## Rationale

Training workloads generate synchronized, high-bandwidth bursts during collective operations. If the fabric topology or load-balancing scheme concentrates these bursts on specific spine paths or leaf groups, persistent hotspots form that reduce throughput and increase latency for affected GPU compute nodes. The design must distribute load uniformly across all available spine paths to prevent any single path from becoming a sustained bottleneck.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum sustained utilization imbalance across spine paths | Shall not exceed 10% deviation from mean utilization |
| Load distribution mechanism | ECMP or adaptive routing across all available spine paths |
| Measurement condition | During synchronized all-reduce operations at 80% or greater fabric utilization |
| Hotspot detection | Monitoring shall identify any spine path or leaf group sustaining utilization above 90% for more than 30 seconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that spine path utilization deviation does not exceed 10% from the mean during synchronized collective operations at 80% or greater fabric utilization, with no spine path sustaining above 90% utilization for more than 30 seconds.
2. **Partial Compliance:** Vendor achieves spine path utilization deviation of 15% or less, or demonstrates adaptive mechanisms that resolve hotspots within 60 seconds.
3. **Non-Compliance:** Spine path utilization deviation exceeds 15%, or persistent hotspots (above 90% for more than 60 seconds) form during synchronized workloads.

## Dependencies

- REQ-TRN-SL-022
- REQ-TRN-SL-027

## References

- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
