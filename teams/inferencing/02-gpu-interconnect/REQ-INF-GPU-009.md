# Requirement: REQ-INF-GPU-009

## Title

Per-GPU Aggregate Interconnect Bandwidth Specification for Inferencing

## Requirement Statement

The vendor **SHALL** document the complete per-GPU aggregate interconnect bandwidth, specifying both intra-node NVLink bandwidth (minimum 900 GB/s per GPU) and inter-node network bandwidth (minimum 400 Gbps per GPU) as separate tiers in the interconnect hierarchy.

## Rationale

GPU interconnect performance depends on the full bandwidth hierarchy — intra-node NVLink and inter-node network. The NVLink tier provides approximately 18x higher bandwidth than the network tier, which drives the design of hierarchical collective algorithms. Vendors must clearly document both tiers so that the evaluation can verify that the interconnect hierarchy supports efficient model-parallel inference. Without explicit documentation of both tiers, it is impossible to evaluate whether hierarchical communication patterns will be efficient or whether the network tier creates a bottleneck.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum intra-node NVLink bandwidth per GPU | 900 GB/s |
| Minimum inter-node network bandwidth per GPU | 400 Gbps (50 GB/s) |
| Target inter-node network bandwidth per GPU | 800 Gbps (100 GB/s) |
| NVLink-to-network bandwidth ratio | Documented and at least 10:1 |
| Aggregate per-node interconnect bandwidth | NVLink domain plus 8 x NIC bandwidth |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides complete documentation of per-GPU bandwidth at each interconnect tier (NVLink and network), with NVLink bandwidth of at least 900 GB/s per GPU and network bandwidth of at least 400 Gbps per GPU, including measured throughput under representative traffic patterns.
2. **Partial Compliance:** Vendor documents aggregate per-node bandwidth but does not break down per-GPU bandwidth at each tier, or NVLink bandwidth is documented but inter-node network bandwidth is not separately specified.
3. **Non-Compliance:** Vendor does not document per-GPU interconnect bandwidth at each tier, or specified bandwidth falls below the minimum at either tier.

## Dependencies

- REQ-INF-GPU-001
- REQ-INF-GPU-004

## References

- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
