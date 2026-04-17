# Requirement: REQ-INF-GPU-001

## Title

Minimum Per-GPU Backend NIC Bandwidth for Inferencing

## Requirement Statement

The backend network **SHALL** provide a minimum of 400 Gbps of dedicated NIC bandwidth per GPU for inter-node inferencing traffic, with the network architecture designed to support 800 Gbps per GPU as the target configuration.

## Rationale

Model-parallel and pipeline-parallel inference across multiple GPU compute nodes requires predictable per-GPU network bandwidth to prevent stalling during batched token generation. At 20,000 GPU scale, insufficient per-GPU bandwidth creates bottlenecks that increase time to first token and reduce tokens-per-second throughput. The 400 Gbps baseline reflects current-generation NIC capabilities, while the 800 Gbps target aligns with next-generation NIC roadmaps and growing model sizes that demand higher inter-node bandwidth.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-GPU NIC bandwidth | 400 Gbps |
| Target per-GPU NIC bandwidth | 800 Gbps |
| NIC interface type | Ethernet (RoCEv2-capable) |
| Aggregate backend bandwidth per 8-GPU node | 3.2 Tbps minimum, 6.4 Tbps target |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates dedicated backend NIC bandwidth of at least 400 Gbps per GPU, with a documented upgrade path or current support for 800 Gbps per GPU, verified under sustained inferencing traffic load.
2. **Partial Compliance:** Vendor provides 400 Gbps per GPU but cannot demonstrate a path to 800 Gbps per GPU within the platform lifecycle, or achieves target bandwidth only under reduced load conditions.
3. **Non-Compliance:** Per-GPU backend NIC bandwidth falls below 400 Gbps, or backend NICs are shared across multiple GPUs reducing effective per-GPU bandwidth.

## Dependencies

- None

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
