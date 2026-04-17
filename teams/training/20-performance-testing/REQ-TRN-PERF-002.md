# Requirement: REQ-TRN-PERF-002

## Title

Job Completion Time Network Overhead Acceptance Test

## Requirement Statement

Network-induced overhead in job completion time (JCT) SHALL NOT exceed 15% of compute-only JCT, measured using an MLPerf Training benchmark workload at full cluster scale with collective operations active.

## Rationale

Job completion time is the ultimate acceptance metric for a training fabric — it captures the combined effect of bandwidth, latency, congestion, and collective efficiency under real workload conditions that synthetic benchmarks cannot fully replicate. When network overhead exceeds 15% of compute-only JCT, GPUs spend more wall-clock time waiting for gradient synchronization than they do computing, directly reducing model FLOPS utilization (MFU) and increasing the cost per trained model. MLPerf Training provides standardized benchmark workloads with defined convergence targets, enabling objective comparison across vendor solutions.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum network overhead as share of compute-only JCT | 15% |
| Benchmark workload | MLPerf Training (standardized convergence target) |
| Test scale | Full cluster scale (all GPU compute nodes active) |
| Measurement method | JCT with network active vs. JCT with simulated zero-latency network baseline |
| Collective operations | All-reduce, all-gather, and reduce-scatter active during measurement |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides MLPerf Training benchmark results at full cluster scale demonstrating network overhead ≤ 15% of compute-only JCT, with methodology, baseline derivation, and raw timing data documented.
2. **Partial Compliance:** Vendor demonstrates ≤ 15% network overhead at reduced scale (e.g., single pod or half cluster) but cannot provide full-cluster results; or achieves ≤ 20% overhead at full scale.
3. **Non-Compliance:** Vendor cannot provide JCT benchmark results, does not support MLPerf Training workloads, or results show network overhead exceeding 20% of compute-only JCT at any tested scale.

## Dependencies

- REQ-TRN-PERF-001

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- MLCommons MLPerf Training (standardized benchmark with defined convergence targets (mlcommons.org))
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
