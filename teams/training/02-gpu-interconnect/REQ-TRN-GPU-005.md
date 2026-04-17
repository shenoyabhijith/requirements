# Requirement: REQ-TRN-GPU-005

## Title

Hierarchical Collective Operation Support for Training

## Requirement Statement

The backend network **SHOULD** support hierarchical collective algorithms that aggregate data within intra-node NVLink domains before traversing the inter-node network, reducing cross-network traffic by at least 50% compared to flat collective algorithms for supported operations.

## Rationale

At 20,000 GPU scale, flat ring all-reduce latency scales linearly with GPU count and becomes prohibitive. Hierarchical collectives such as tree all-reduce reduce latency scaling to logarithmic — doubling GPUs adds only one additional hop. By aggregating gradients within the 8-GPU NVLink domain (900 GB/s to 1.8 TB/s bandwidth) before sending across the inter-node network (400-800 Gbps per GPU), hierarchical algorithms reduce inter-node traffic volume and spine-tier load. This is the standard production approach for large-scale training.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Inter-node traffic reduction | At least 50% compared to flat all-reduce |
| Intra-node aggregation bandwidth | NVLink bandwidth (900 GB/s or greater per GPU) |
| Supported collective operations | All-reduce, all-gather, reduce-scatter |
| Latency scaling | Logarithmic with GPU count (tree-based) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates hierarchical collective operation support with measurable inter-node traffic reduction of at least 50% compared to flat all-reduce, with NVLink-local aggregation completing before inter-node transfers begin.
2. **Partial Compliance:** Hierarchical collectives are supported for some but not all collective operations (e.g., all-reduce but not reduce-scatter), or traffic reduction is between 30% and 50%.
3. **Non-Compliance:** Network design does not support hierarchical collective algorithms, or all collective operations use flat algorithms that traverse the inter-node network without intra-node aggregation.

## Dependencies

- REQ-TRN-GPU-001
- REQ-TRN-GPU-004

## References

- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
