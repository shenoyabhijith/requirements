# Requirement: REQ-INF-CG-001

## Title

Response-Time-Aware Congestion Management

## Requirement Statement

The inference network **SHALL** manage congestion in a manner that protects response-time consistency, with P99 latency not exceeding 2x the unloaded baseline during congestion events lasting less than 5 seconds.

## Rationale

Inference services have strict latency SLAs — clients expect consistent sub-second response times. Unlike training workloads where throughput is the primary metric, inference performance is measured by tail latency. Congestion management must prioritize keeping P99 latency bounded rather than maximizing aggregate throughput. A congestion event that doubles aggregate throughput but causes 10x latency spikes for 1% of requests is a failure for inference even though it would be acceptable for training.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| P99 latency bound during congestion | Not exceeding 2x unloaded baseline for transient events (less than 5 seconds) |
| P99 latency bound during sustained congestion | Not exceeding 5x unloaded baseline for sustained events (5-60 seconds) |
| Request drop rate | Less than 0.1% of requests dropped due to congestion under normal peak conditions |
| Congestion response priority | Latency stability prioritized over throughput maximization |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** P99 latency stays within 2x baseline during transient congestion and 5x during sustained congestion; request drop rate is below 0.1% under normal peak; congestion mechanisms prioritize latency stability.
2. **Partial Compliance:** P99 latency exceeds 2x but remains below 5x during transient events, or request drop rate is between 0.1% and 1%.
3. **Non-Compliance:** Congestion causes unbounded latency spikes, or request drop rate exceeds 1% under normal peak conditions.

## Dependencies

- None

## References

- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
