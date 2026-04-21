# Requirement: REQ-INF-STOR-001

## Title

Minimum Storage Network Bandwidth per Inference GPU Compute Node

## Requirement Statement

The network infrastructure **SHALL** provide a minimum of 100 Gb/s of non-blocking storage network bandwidth per GPU compute node to the parallel filesystem, measured as sustained sequential read throughput from a single node under otherwise-unloaded storage fabric conditions.

## Rationale

Inference services reload model weights frequently, whether during canary rollouts, A/B experiments, or cache refills on cold-start, and those reloads must complete in seconds to minimize warm-up tail latency on time-to-first-token. A per-node bandwidth floor is the correct specification shape because a cluster-aggregate number can be met while individual nodes are starved, which is the failure mode that actually shows up in production. 100 Gb/s is the widely-validated minimum for modern GPU inference nodes and aligns with current NVIDIA reference architectures.

## Category

- **Domain:** Storage Networking
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Per-node storage bandwidth | 100 Gb/s or greater, sustained sequential read |
| Measurement condition | Single node under otherwise-unloaded storage fabric |
| Non-blocking topology | No oversubscription between the inference node and the parallel filesystem |
| Scope | 100% of GPU compute nodes in the inference fabric |
| Direction | Applies to both read and write paths |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via benchmark, sustained 100 Gb/s or greater sequential read throughput from a single GPU compute node to the parallel filesystem with all other nodes idle.
2. **Partial Compliance:** Vendor meets the aggregate bandwidth target in cluster-wide tests but cannot demonstrate 100 Gb/s per-node under single-node measurement, or oversubscription exists on the storage path.
3. **Non-Compliance:** Sustained per-node storage bandwidth is below 100 Gb/s, or the vendor specifies only cluster-aggregate throughput with no per-node guarantee.

## Dependencies

- None

## References

- IEEE 802.3 (Ethernet, for 100 Gb/s and higher port speeds)
- IEEE 802.1Qbb (Priority-based Flow Control for lossless storage transport)
- SNIA NVMe-oF Transport Binding Specifications
- NVMe-oF Specification (NVM Express over Fabrics)
- IBTA RoCEv2 Specification
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
