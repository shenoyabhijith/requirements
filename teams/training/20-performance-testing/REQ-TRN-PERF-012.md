# Requirement: REQ-TRN-PERF-012

## Title

Required Performance Test Phases

## Requirement Statement

The performance test plan **SHALL** include baseline testing, stress testing, scale testing, failover testing, and endurance testing as five distinct, sequentially gated test phases.

## Rationale

Combining all test types into a single undifferentiated pass makes it impossible to isolate whether a failure is caused by a basic configuration error, a capacity limitation, or a resilience gap. Sequential gating ensures that foundational correctness is confirmed before performance limits are explored, and that performance limits are confirmed before failure behavior is tested. This structure prevents wasted effort — stress testing a fabric with baseline defects produces misleading results, and failover testing a fabric that cannot sustain baseline throughput is meaningless.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Phase 1 — Baseline | Link speed, packet integrity, routing correctness, MTU consistency, and end-to-end connectivity verification for all defined paths |
| Phase 2 — Stress | System behavior at expected peak demand and at 120% of expected peak demand |
| Phase 3 — Scale | Performance validation as node count, flow count, and job size increase from minimum to maximum design capacity |
| Phase 4 — Failover | Link, switch, and node failure scenarios with recovery-time and throughput-preservation measurements |
| Phase 5 — Endurance | Long-duration sustained operation per REQ-TRN-PERF-003 |
| Phase gating | Each phase must pass before proceeding to the next phase |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Test plan defines all five phases with documented entry and exit criteria for each; phases are sequentially gated so that each must pass before the next begins; Phase 1 baseline results are documented before any performance or stress testing.
2. **Partial Compliance:** Test plan includes all five test types but they are not sequentially gated, or entry/exit criteria are not defined for one or more phases.
3. **Non-Compliance:** Test plan omits one or more of the five required phases, or all testing is conducted as a single undifferentiated pass.

## Dependencies

- REQ-TRN-PERF-011

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
