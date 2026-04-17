# Requirement: REQ-TRN-PERF-001

## Title

NCCL All-Reduce Bus Bandwidth Acceptance Test at Pod Scale

## Requirement Statement

The network fabric SHALL demonstrate NCCL all-reduce bus bandwidth of at least 90% of theoretical link speed for message sizes of 256 MB or larger, measured at pod scale using a minimum of 1,024 GPU compute nodes with the NCCL `all_reduce_perf` benchmark.

## Rationale

All-reduce is the dominant collective operation in distributed training, synchronizing gradient tensors across all GPU compute nodes after each backward pass. Bus bandwidth efficiency below 90% at pod scale indicates the network fabric cannot sustain the gradient synchronization throughput required to keep GPUs computing, directly increasing job completion time and reducing model FLOPS utilization (MFU). Validating at pod scale rather than at small node counts ensures that incast patterns, ECMP load distribution, and buffer behavior under realistic collective traffic are all exercised.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum NCCL all-reduce bus bandwidth efficiency | 90% of theoretical link speed |
| Minimum message size for test | 256 MB |
| Minimum GPU compute node count for test | 1,024 nodes |
| Benchmark tool | NCCL `all_reduce_perf` (NVIDIA NCCL Tests) |
| Measurement condition | Steady-state operation with PFC and ECN enabled |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates NCCL all-reduce bus bandwidth ≥ 90% of theoretical link speed at 256 MB message size across ≥ 1,024 GPU compute nodes, with test logs and methodology provided.
2. **Partial Compliance:** Vendor demonstrates ≥ 90% bus bandwidth at small scale (fewer than 1,024 nodes) or at message sizes smaller than 256 MB, but cannot provide pod-scale results; or achieves ≥ 80% bus bandwidth at full pod scale.
3. **Non-Compliance:** Vendor cannot provide NCCL benchmark results, or results show bus bandwidth below 80% of theoretical link speed at any tested scale.

## Dependencies

- None

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 2889 (Benchmarking Methodology for LAN Switching Devices)
- NVIDIA NCCL Tests (`all_reduce_perf` benchmark (github.com/NVIDIA/nccl-tests))
- MLCommons MLPerf Training (standardized benchmark with defined convergence targets (mlcommons.org))
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
