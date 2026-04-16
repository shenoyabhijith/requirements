# Requirement: REQ-INF-MON-006

## Title

Time-Aligned Correlation Between Infrastructure and Application Metrics

## Requirement Statement

The telemetry system **SHALL** support correlation between infrastructure events and application-level service degradation using time-aligned metrics with a maximum clock drift of 1 second between any two data sources, enforced through NTP or PTP synchronization across all monitored devices and collectors.

## Rationale

Inference service degradation often results from infrastructure events such as link flaps, congestion episodes, or optic degradation. Without time-aligned metrics, operators cannot reliably determine whether a network event caused an application-level latency spike. A maximum 1-second drift ensures that infrastructure and application telemetry can be meaningfully overlaid during incident investigation, reducing mean time to root cause.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum clock drift between data sources | 1 second |
| Time synchronization protocol | NTP (stratum 3 or better) or IEEE 1588 PTP |
| Timestamp format | UTC with millisecond precision or better |
| Correlation scope | Network device metrics, collector timestamps, and application-level metrics |
| Synchronization monitoring | Drift exceeding 500 milliseconds shall generate a warning alarm |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates NTP or PTP synchronization across all monitored devices and collectors with measured drift below 1 second, timestamps in UTC with millisecond precision, and drift-monitoring alarms at the 500-millisecond threshold.
2. **Partial Compliance:** Vendor provides time synchronization but cannot guarantee drift below 1 second across all devices, or timestamps lack millisecond precision.
3. **Non-Compliance:** Vendor does not enforce time synchronization across telemetry sources, or timestamps are device-local without UTC normalization.

## Dependencies

- REQ-INF-MON-002

## References

- RFC 5905 (NTPv4)
- IEEE 1588-2019 (Precision Time Protocol)
- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
