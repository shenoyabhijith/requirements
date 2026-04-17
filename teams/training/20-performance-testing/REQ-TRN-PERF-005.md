# Requirement: REQ-TRN-PERF-005

## Title

GPU Utilization Acceptance Test During Distributed Training Collective Load

## Requirement Statement

During a full-scale distributed training acceptance run with active collective operations, average GPU utilization across all GPU compute nodes SHALL be at least 85%, confirming that network bandwidth and latency are not the primary bottleneck for gradient synchronization.

## Rationale

GPU utilization during collective operations is the definitive measure of whether the network can feed the GPU pipeline fast enough to prevent compute stalls. When collective operations are network-bound — because the fabric lacks sufficient bandwidth, has excessive latency, or experiences congestion — GPUs sit idle waiting for gradients, reducing model FLOPS utilization (MFU) and increasing job completion time and cost per trained model. A threshold of 85% average utilization reflects the practical operating point of well-tuned AI training fabrics and provides a clear, workload-grounded pass/fail criterion that complements lower-level NCCL bus bandwidth benchmarks.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum average GPU utilization during collective operations | 85% |
| Measurement scope | All GPU compute nodes in the cluster |
| Workload type | Full-scale distributed training with all-reduce, all-gather, and reduce-scatter active |
| Measurement duration | Sustained over a minimum 30-minute representative training window |
| Utilization metric | Percentage of time GPUs are actively computing vs. waiting for network I/O |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides GPU utilization telemetry showing average utilization ≥ 85% across all GPU compute nodes during a sustained collective-operation training window of ≥ 30 minutes at full cluster scale, with per-node utilization distributions and measurement methodology documented.
2. **Partial Compliance:** Vendor demonstrates average GPU utilization of 75–84% at full scale, or ≥ 85% at reduced scale (e.g., single pod) but cannot provide full-cluster results.
3. **Non-Compliance:** Vendor cannot provide GPU utilization telemetry correlated with network collective operations, or average GPU utilization falls below 75% during the acceptance test window.

## Dependencies

- REQ-TRN-PERF-001
- REQ-TRN-PERF-002

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- MLCommons MLPerf Training (mlcommons.org)
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
