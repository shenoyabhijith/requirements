# Requirement: REQ-TRN-PERF-015

## Title

Mixed-Workload Performance Validation

## Requirement Statement

The test plan **SHALL** include validation of mixed-workload conditions, including RDMA plus storage traffic, RDMA plus management traffic, and RDMA plus application traffic operating simultaneously where these traffic classes share any portion of the network infrastructure.

## Rationale

Individual traffic-class benchmarks run in isolation do not reveal interference effects that occur when multiple traffic types compete for shared resources. In production, RDMA collective operations, distributed storage I/O, management telemetry, and application API traffic coexist on the fabric simultaneously. Without mixed-workload testing, interactions such as storage bursts triggering PFC pauses that stall RDMA flows, or management polling consuming queue capacity during collective operations, remain undetected until they degrade production GPU utilization and job completion time.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Required traffic mixes | RDMA + storage, RDMA + management, RDMA + application, and all four classes simultaneously |
| RDMA performance baseline | RDMA throughput and latency measured in isolation before mixed testing to establish reference values |
| Degradation threshold | RDMA throughput SHALL NOT degrade more than 5% and RDMA P99 latency SHALL NOT increase more than 10% relative to isolated baseline when mixed traffic is present |
| Storage traffic profile | Representative checkpoint write and read patterns at expected production volumes |
| Management traffic profile | Telemetry export, health polling, and automation API traffic at expected production rates |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates mixed-workload testing for all four required traffic combinations; RDMA throughput degrades by no more than 5% and P99 latency increases by no more than 10% relative to the isolated RDMA baseline; storage and management traffic profiles are representative of production volumes.
2. **Partial Compliance:** Vendor performs mixed-workload testing but covers fewer than four traffic combinations, or RDMA degradation exceeds the specified thresholds, or traffic profiles are not representative of production volumes.
3. **Non-Compliance:** Vendor does not perform mixed-workload testing, or all performance benchmarks are conducted with only a single traffic class active.

## Dependencies

- REQ-TRN-PERF-012
- REQ-TRN-PERF-001

## References

- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`
- `research/topics/storage-networking-checkpoints.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
