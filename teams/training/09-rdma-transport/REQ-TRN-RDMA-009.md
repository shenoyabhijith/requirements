# Requirement: REQ-TRN-RDMA-009

## Title

RDMA Latency Targets

## Requirement Statement

Intra-pod RDMA latency **SHALL NOT** exceed 5 microseconds and intra-rail RDMA latency **SHALL NOT** exceed 2 microseconds, measured at the application layer under 80% sustained fabric load.

## Rationale

Distributed training collective operations such as all-reduce are latency-sensitive because every GPU in the collective must wait for the slowest participant to complete. Excessive RDMA latency directly extends the synchronization barrier, reducing GPU utilization and increasing job completion time. Defining explicit latency thresholds at realistic load levels (80% fabric utilization) ensures that the fabric meets performance expectations under production conditions rather than only under idle or lightly loaded test scenarios.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Intra-rail RDMA latency | SHALL NOT exceed 2 microseconds (application-layer, one-way) |
| Intra-pod RDMA latency | SHALL NOT exceed 5 microseconds (application-layer, one-way) |
| Measurement point | Application-layer RDMA write or send completion, including NIC processing |
| Load condition | 80% sustained fabric utilization across the measurement path |
| Measurement method | Minimum 10,000 samples collected over a minimum 60-second measurement window |
| Percentile reporting | 50th, 99th, and 99.9th percentile latencies SHALL be reported |
| Message size | 4 KB RDMA write operations for latency measurement |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates intra-rail RDMA latency at or below 2 microseconds and intra-pod RDMA latency at or below 5 microseconds at the 99th percentile, measured at the application layer under 80% sustained fabric load with at least 10,000 samples over 60 seconds; 50th, 99th, and 99.9th percentile latencies are reported.
2. **Partial Compliance:** Vendor meets latency thresholds at the 50th percentile but exceeds them at the 99th percentile, or meets thresholds at less than 80% fabric load.
3. **Non-Compliance:** Vendor cannot demonstrate RDMA latency at or below the specified thresholds under load, or does not measure latency at the application layer.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-007

## References

- InfiniBand Trade Association — RoCEv2 Specification
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
