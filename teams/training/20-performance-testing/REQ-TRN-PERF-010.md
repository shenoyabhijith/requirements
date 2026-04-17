# Requirement: REQ-TRN-PERF-010

## Title

Training Acceptance Test Documentation and Pass/Fail Matrix

## Requirement Statement

The vendor SHALL provide a complete acceptance test documentation package covering all 9 performance test phases defined in REQ-TRN-PERF-001 through REQ-TRN-PERF-009, including a pass/fail result for each phase, the methodology and tooling used, raw measurement data in machine-readable format, and MLPerf Training benchmark logs where applicable.

## Rationale

Without a structured test documentation package, individual benchmark results cannot be compared across vendors on a common basis, raw data cannot be independently verified, and gaps in test coverage may go undetected. At 20,000 GPU scale, procurement decisions represent a significant capital commitment; a complete pass/fail matrix with methodology, raw data, and standardized MLPerf benchmark results transforms vendor claims into auditable evidence that the network meets the performance and resilience targets required for production training workloads. Requiring MLPerf Training logs in addition to NCCL benchmarks ensures that results are expressed in a standardized format comparable across vendors and across procurement cycles.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Required test phases | All performance tests defined in REQ-TRN-PERF-001 through REQ-TRN-PERF-009 |
| Pass/fail result | One documented result per defined test phase |
| Methodology documentation | Traffic generator configuration, NCCL benchmark parameters, and test topology for each phase |
| Raw data | Timestamped NCCL benchmark logs and packet counter exports in machine-readable format |
| MLPerf Training logs | Required for REQ-TRN-PERF-002 (JCT overhead) and REQ-TRN-PERF-005 (GPU utilization) |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides a structured acceptance test document with a pass/fail result, methodology description, tooling specification, and raw measurement data for each test phase defined in REQ-TRN-PERF-001 through REQ-TRN-PERF-009, including MLPerf Training logs for applicable phases.
2. **Partial Compliance:** Vendor provides pass/fail results and methodology for all required test phases but omits MLPerf Training logs; or provides complete documentation for a subset of the required test phases.
3. **Non-Compliance:** Vendor cannot provide structured acceptance test documentation, or the documentation covers fewer than 50% of the required test phases, or no raw NCCL benchmark logs are included.

## Dependencies

- REQ-TRN-PERF-001
- REQ-TRN-PERF-002
- REQ-TRN-PERF-003
- REQ-TRN-PERF-004
- REQ-TRN-PERF-005
- REQ-TRN-PERF-006
- REQ-TRN-PERF-007
- REQ-TRN-PERF-008
- REQ-TRN-PERF-009

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- MLCommons MLPerf Training (mlcommons.org)
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- Ultra Ethernet Consortium 1.0 — compliance testing framework
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
