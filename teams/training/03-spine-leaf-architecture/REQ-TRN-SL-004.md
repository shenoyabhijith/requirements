# Requirement: REQ-TRN-SL-004

## Title

Predictable Low-Latency Forwarding Across the Fabric

## Requirement Statement

The spine-leaf fabric **SHALL** provide predictable low-latency forwarding between GPU compute nodes, storage systems, management systems, and service endpoints, with maximum leaf-to-leaf latency not exceeding 5 microseconds under 80% fabric load.

## Rationale

Distributed training collective operations such as all-reduce are latency-sensitive because every participating GPU must synchronize before proceeding. Tail latency directly extends job completion time and reduces GPU utilization across thousands of devices. A strict latency ceiling under realistic load conditions ensures that the fabric does not become the bottleneck during peak collective traffic bursts, which commonly drive fabric utilization above 70%.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum leaf-to-leaf latency | 5 microseconds |
| Measurement condition | 80% aggregate fabric load |
| Latency measurement point | Ingress leaf port to egress leaf port |
| Traffic pattern | Representative mix of collective operations and storage I/O |
| Latency percentile for compliance | 99th percentile |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 99th-percentile leaf-to-leaf latency at or below 5 microseconds under 80% fabric load using traffic patterns representative of distributed training and storage I/O.
2. **Partial Compliance:** Vendor achieves 5-microsecond latency at the 95th percentile but exceeds 5 microseconds at the 99th percentile, with a documented mitigation plan.
3. **Non-Compliance:** Vendor cannot demonstrate leaf-to-leaf latency below 5 microseconds at 80% load at any measured percentile, or does not provide latency test results under load.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- `research/topics/switching-fabric-performance.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
