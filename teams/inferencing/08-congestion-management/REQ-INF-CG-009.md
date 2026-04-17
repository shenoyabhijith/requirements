# Requirement: REQ-INF-CG-009

## Title

Congestion Parameter Validation Against Inference Traffic Patterns

## Requirement Statement

Buffer, queue, and threshold settings **SHALL** be validated against real or representative inference traffic patterns, with validation conducted at a minimum of 50% and 100% of expected peak inference request rate.

## Rationale

Congestion parameters tuned against synthetic traffic or training-style workloads will not perform correctly for inference traffic, which has fundamentally different characteristics — many short flows, fan-out/fan-in patterns, bursty arrival rates, and mixed request sizes. Validation with representative inference traffic ensures that ECN thresholds, buffer allocations, and queue weights actually deliver the intended latency and loss behavior under the traffic patterns the production system will experience.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Validation load levels | Minimum 50% and 100% of expected peak inference request rate |
| Traffic pattern | Representative inference traffic including request size distribution, arrival rate distribution, and fan-out ratio |
| Parameters validated | ECN thresholds, PFC headroom, buffer allocations, queue weights, and rate-limiting settings |
| Pass criteria | P99 latency within design targets and packet loss within tolerance at both load levels |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Congestion parameters are validated at 50% and 100% of peak with representative inference traffic; P99 latency and loss meet design targets at both levels; validation results are documented.
2. **Partial Compliance:** Validation is performed at one load level only, or traffic is not representative of inference patterns.
3. **Non-Compliance:** No congestion parameter validation is performed with inference traffic, or validation uses only synthetic/training-style traffic.

## Dependencies

- REQ-INF-CG-007
- REQ-INF-CG-008

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- `research/topics/performance-testing-acceptance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
