# Requirement: REQ-TRN-SL-021

## Title

Minimum Per-GPU NIC Port Bandwidth in Training Fabric

## Requirement Statement

The training fabric **SHALL** be constructed to support high-bandwidth, low-latency east-west communication across large-scale GPU clusters at a minimum of 400 Gbps per GPU NIC port.

## Rationale

Distributed training workloads generate sustained east-west traffic during collective operations such as all-reduce and all-gather. Each GPU NIC port must have a dedicated 400 Gbps path to avoid becoming a bottleneck during gradient synchronization. Insufficient per-port bandwidth directly increases job completion time and reduces GPU utilization across the training cluster.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum bandwidth per GPU NIC port | 400 Gbps |
| Traffic pattern | East-west dominant (collective operations) |
| Latency target (intra-pod) | Shall not exceed 5 microseconds leaf-to-leaf |
| Scale | 20,000 GPUs minimum |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 400 Gbps or greater sustained throughput per GPU NIC port across the spine-leaf fabric during concurrent collective operations at full cluster scale.
2. **Partial Compliance:** Vendor provides 400 Gbps per GPU NIC port but cannot demonstrate sustained throughput at full cluster scale under concurrent load.
3. **Non-Compliance:** Per-GPU NIC port bandwidth is below 400 Gbps, or the fabric architecture introduces persistent bottlenecks that prevent achieving line-rate east-west communication.

## Dependencies

- None

## References

- IEEE 802.3df-2024 (800GbE PHY)
- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
