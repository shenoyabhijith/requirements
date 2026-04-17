# Requirement: REQ-TRN-PERF-006

## Title

NCCL All-Gather and Reduce-Scatter Bus Bandwidth Acceptance Test

## Requirement Statement

The network fabric SHALL demonstrate NCCL all-gather and reduce-scatter bus bandwidth of at least 90% of theoretical link speed for message sizes of 256 MB or larger, measured at pod scale using a minimum of 1,024 GPU compute nodes.

## Rationale

Modern large language model training relies on parallelism strategies — including tensor parallelism and pipeline parallelism — that rely heavily on all-gather and reduce-scatter collectives in addition to all-reduce. A fabric that meets the all-reduce bandwidth target but underperforms for all-gather or reduce-scatter will still bottleneck training throughput for these parallelism strategies. Testing all three collective types ensures the acceptance suite covers the complete communication pattern space used by production LLM training workloads, not just the most commonly benchmarked operation.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum bus bandwidth efficiency (all-gather) | 90% of theoretical link speed |
| Minimum bus bandwidth efficiency (reduce-scatter) | 90% of theoretical link speed |
| Minimum message size for test | 256 MB |
| Minimum GPU compute node count | 1,024 nodes |
| Benchmark tools | NCCL `all_gather_perf` and `reduce_scatter_perf` |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides NCCL `all_gather_perf` and `reduce_scatter_perf` results demonstrating ≥ 90% bus bandwidth efficiency at 256 MB message size across ≥ 1,024 GPU compute nodes for both collective types, with test logs and methodology documented.
2. **Partial Compliance:** Vendor demonstrates ≥ 90% efficiency for one of the two collective types but not both; or achieves ≥ 90% efficiency at smaller scale (fewer than 1,024 nodes); or achieves 80–89% efficiency at full pod scale for both types.
3. **Non-Compliance:** Vendor cannot provide NCCL all-gather or reduce-scatter benchmark results at pod scale, or results show bus bandwidth below 80% of theoretical link speed for either collective type.

## Dependencies

- REQ-TRN-PERF-001

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- NVIDIA NCCL Tests — `all_gather_perf`, `reduce_scatter_perf` (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
