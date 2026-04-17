# Requirement: REQ-TRN-QOS-012

## Title

QoS Testing Under Representative Load

## Requirement Statement

QoS mechanisms **SHALL** be tested under representative training load to confirm that traffic receives the intended service treatment, with testing conducted at a minimum of 50% and 100% of designed aggregate throughput.

## Rationale

QoS behavior under light load tells you nothing about how queues, scheduling, and buffer management perform when the fabric is under real demand. Scheduling weights, PFC thresholds, and ECN marking only activate when queues build — which only happens under load. Testing at both 50% and 100% of designed throughput validates that the QoS design functions correctly at production operating points and at peak, rather than only under idle or lightly loaded conditions.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Test load levels | Minimum 50% and 100% of designed aggregate throughput |
| Traffic mix | Representative mix of RDMA, storage, management, and telemetry traffic at production-expected ratios |
| Measurements | Per-queue throughput, latency, loss, scheduling behavior, PFC activation, and ECN marking rate |
| Pass criteria | Each traffic class receives throughput within 10% of its designed allocation; RDMA class experiences zero loss under normal conditions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** QoS is tested at 50% and 100% of aggregate throughput with representative traffic mix; per-queue measurements confirm each class receives throughput within 10% of allocation; RDMA class has zero loss; PFC and ECN behavior is documented.
2. **Partial Compliance:** Testing is performed at one load level only, or traffic mix is not representative, or per-queue measurements are incomplete.
3. **Non-Compliance:** QoS mechanisms are not tested under load, or testing uses only single-class traffic without a representative mix.

## Dependencies

- REQ-TRN-QOS-011
- REQ-TRN-PERF-012

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/performance-testing-acceptance.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
