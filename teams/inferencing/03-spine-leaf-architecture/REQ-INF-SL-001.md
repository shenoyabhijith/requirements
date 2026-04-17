# Requirement: REQ-INF-SL-001

## Title

Predictable Low-Latency Leaf-to-Leaf Communication for Inference Traffic

## Requirement Statement

The inference fabric **SHALL** support predictable low-latency communication between inference GPUs, service gateways, storage systems, and application delivery points with P99 leaf-to-leaf latency not exceeding 10 microseconds.

## Rationale

Inference workloads are latency-sensitive because each user-facing request traverses multiple network hops between GPU compute nodes, model-serving endpoints, and storage tiers. Unpredictable or elevated latency increases token-generation time and degrades the end-user experience. A P99 threshold ensures that tail latency outliers remain bounded even under production load, protecting service-level objectives for real-time inference applications.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| P99 leaf-to-leaf latency | Shall not exceed 10 microseconds |
| Measurement condition | Under steady-state production load at 80% fabric utilization |
| Traffic patterns included | GPU-to-GPU, GPU-to-storage, GPU-to-gateway, gateway-to-client |
| Measurement points | Ingress leaf port to egress leaf port |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates P99 leaf-to-leaf latency of 10 microseconds or less under steady-state load at 80% fabric utilization across all specified traffic patterns.
2. **Partial Compliance:** Vendor achieves P99 latency between 10 and 15 microseconds, or meets the threshold for some but not all traffic patterns.
3. **Non-Compliance:** Vendor cannot demonstrate P99 leaf-to-leaf latency below 15 microseconds, or latency is unpredictable with high variance under load.

## Dependencies

- REQ-INF-SF-001

## References

- RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
