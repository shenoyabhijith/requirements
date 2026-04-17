# Requirement: REQ-TRN-PERF-003

## Title

72-Hour Sustained NCCL Stability Acceptance Test

## Requirement Statement

The network fabric SHALL sustain continuous NCCL collective operations for a minimum of 72 hours with zero collective errors and throughput degradation not exceeding 2% relative to the initial measurement taken at the start of the test window.

## Rationale

Distributed training jobs for large language models routinely run for days to weeks; a fabric that passes short-burst benchmarks but degrades under sustained load will silently slow long-running jobs or trigger expensive job restarts that waste accumulated GPU compute hours. A 72-hour continuous test exercises thermal behavior, link quality drift, memory leaks in switching software, and periodic control-plane activity that do not appear in shorter benchmark windows. Zero collective errors is a hard requirement because a single NCCL error terminates the entire training job across all GPU compute nodes.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum continuous test duration | 72 hours |
| Maximum permitted NCCL collective errors | 0 (zero) |
| Maximum throughput degradation from initial measurement | 2% |
| Collective operation types | All-reduce, all-gather, and reduce-scatter |
| Minimum GPU compute node count | Same scale as REQ-TRN-PERF-001 (≥ 1,024 nodes) |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides continuous NCCL benchmark logs covering ≥ 72 hours with zero collective errors and ≤ 2% throughput degradation from start to end of the test window, at ≥ 1,024 GPU compute nodes.
2. **Partial Compliance:** Vendor provides logs for a shorter continuous test window (e.g., 24–48 hours) with zero errors and ≤ 2% degradation, but cannot demonstrate a full 72-hour run; or achieves 72 hours with ≤ 1 recoverable error and ≤ 5% throughput degradation.
3. **Non-Compliance:** Vendor cannot provide sustained NCCL test logs, results show collective errors during the test window, or throughput degradation exceeds 5% relative to the initial measurement.

## Dependencies

- REQ-TRN-PERF-001

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- NVIDIA NCCL Tests — `all_reduce_perf`, `all_gather_perf`, `reduce_scatter_perf` (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
