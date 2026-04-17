# Requirement: REQ-INF-PERF-009

## Title

24-Hour Sustained Inference Load Stability Acceptance Test

## Requirement Statement

The network fabric SHALL sustain continuous inference serving traffic for a minimum of 24 hours with throughput degradation not exceeding 1% relative to the initial measurement and zero unplanned forwarding interruptions.

## Rationale

Inferencing services operate continuously in production, often serving user traffic around the clock without maintenance windows; a fabric that performs well during short acceptance tests but degrades under sustained production-like load violates the availability expectations of LLM API services. A 24-hour continuous stability test exercises thermal stabilization, buffer memory behavior under sustained load, control-plane polling activity, and any periodic software processes that do not manifest in short-burst benchmarks. The 1% degradation ceiling is tighter than the training equivalent because inferencing SLAs are more sensitive to gradual throughput decline — any degradation directly reduces tokens-per-second capacity.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum continuous test duration | 24 hours |
| Maximum throughput degradation from initial measurement | 1% |
| Maximum unplanned forwarding interruptions | 0 (zero) |
| Load level during test | 70% of rated frontend aggregate bandwidth |
| Traffic pattern | Bidirectional inference request and response flows |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides traffic monitoring logs covering ≥ 24 continuous hours at 70% frontend load showing ≤ 1% throughput degradation from start to end of the test window and zero unplanned forwarding interruptions, with timestamped throughput samples at ≤ 5-minute intervals.
2. **Partial Compliance:** Vendor provides a 12–23-hour continuous test log showing ≤ 1% degradation and zero interruptions; or achieves 24 hours with ≤ 2% degradation and zero interruptions.
3. **Non-Compliance:** Vendor cannot provide sustained traffic monitoring logs, the test window is shorter than 12 hours, or results show any unplanned forwarding interruption or throughput degradation exceeding 2%.

## Dependencies

- REQ-INF-PERF-001
- REQ-INF-PERF-006

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- `research/topics/performance-testing-acceptance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
