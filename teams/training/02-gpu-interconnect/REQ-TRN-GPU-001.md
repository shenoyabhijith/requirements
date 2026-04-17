# Requirement: REQ-TRN-GPU-001

## Title

Minimum Per-GPU Backend NIC Bandwidth for Training

## Requirement Statement

The backend network **SHALL** provide a minimum of 400 Gbps of dedicated NIC bandwidth per GPU for inter-node training collective operations, with the network architecture designed to support 800 Gbps per GPU as the target configuration.

## Rationale

Distributed training relies on collective operations such as all-reduce, all-gather, and reduce-scatter that are bandwidth-bound across the inter-node network. All-reduce throughput scales directly with per-GPU network bandwidth, and insufficient bandwidth extends gradient synchronization time, reducing GPU utilization across the entire training job. At 20,000 GPU scale, even small per-GPU bandwidth deficits compound into significant job completion time increases. The 800 Gbps target aligns with next-generation NIC capabilities needed for scaling frontier model training.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-GPU NIC bandwidth | 400 Gbps |
| Target per-GPU NIC bandwidth | 800 Gbps |
| NIC interface type | Ethernet (RoCEv2-capable) |
| Aggregate backend bandwidth per 8-GPU node | 3.2 Tbps minimum, 6.4 Tbps target |
| Sustained throughput under all-reduce | At least 95% of line rate |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates dedicated backend NIC bandwidth of at least 400 Gbps per GPU with sustained throughput of at least 95% of line rate during all-reduce operations, and a documented upgrade path or current support for 800 Gbps per GPU.
2. **Partial Compliance:** Vendor provides 400 Gbps per GPU but sustained throughput during all-reduce falls between 80% and 95% of line rate, or vendor cannot demonstrate a path to 800 Gbps per GPU.
3. **Non-Compliance:** Per-GPU backend NIC bandwidth falls below 400 Gbps, or backend NICs are shared across multiple GPUs reducing effective per-GPU bandwidth below the minimum.

## Dependencies

- None

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
