# Requirement: REQ-INF-CG-013

## Title

Network-Application Congestion Correlation

## Requirement Statement

Operators **SHOULD** be able to correlate network congestion telemetry with inference application performance metrics, with network and application metrics aligned to a common time base with accuracy of 1 second or better.

## Rationale

A network congestion event only matters if it affects application performance. Operators need to correlate network metrics (queue depth, ECN rate, PFC pauses) with application metrics (request latency, error rate, throughput) to determine whether a network event caused an application impact. Without time-aligned correlation, operators cannot distinguish between network-induced latency and compute-induced latency, leading to misdiagnosis and wasted troubleshooting effort.

## Category

- **Domain:** Congestion Management
- **Priority:** Medium
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Time alignment | Network and application metrics aligned to common time base with 1-second accuracy |
| Time synchronization | All network devices and inference hosts synchronized via NTP or PTP with maximum drift of 1 second |
| Correlation capability | Metrics exportable to a common observability platform (e.g., Prometheus, Grafana, or equivalent) |
| Correlation dimensions | Metrics correlatable by port, switch, rack, pod, tenant, and model/service |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Network and application metrics are time-aligned to 1-second accuracy; all devices use NTP/PTP; metrics are exportable to a common platform; correlation by port, rack, pod, tenant, and service is supported.
2. **Partial Compliance:** Time alignment is coarser than 1 second (up to 5 seconds), or correlation dimensions are limited (e.g., port only, not tenant).
3. **Non-Compliance:** No capability exists to correlate network congestion with application performance, or time synchronization is not deployed.

## Dependencies

- REQ-INF-CG-011
- REQ-INF-CG-012

## References

- RFC 5905 — Network Time Protocol Version 4
- IEEE 1588 — Precision Time Protocol (PTP)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
