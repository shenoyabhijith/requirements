# Requirement: REQ-INF-QOS-011

## Title

Per-Class Queue and Latency Monitoring for Inference Traffic

## Requirement Statement

The operator **SHALL** monitor queue occupancy, latency, drop events, and class utilization for inference traffic classes, with per-class counters exported at intervals of 5 seconds or less on every port that implements QoS policies.

## Rationale

Without per-class monitoring, operators cannot determine whether a latency spike is caused by the real-time inference queue being congested or by a batch inference queue overflowing and affecting shared resources. Per-class visibility enables targeted troubleshooting and capacity planning for each service tier independently, preventing operators from over-provisioning the entire fabric when only one class is experiencing issues.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Monitored metrics per class | Queue occupancy (current/peak), per-class throughput, per-class drop count, per-class latency (where hardware-supported) |
| Export interval | 5 seconds or less |
| Coverage | 100% of inference-path leaf and spine switches |
| Historical retention | Minimum 24 hours of per-class monitoring data |
| Alerting | Threshold-based alerts per class (e.g., real-time inference queue above 60% for 30 seconds) |
| Class identification | Counters labeled by traffic class name or DSCP/priority value |
| Export format | Counters exportable via gNMI, SNMP, or REST API |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Per-class queue, throughput, drop, and latency metrics exported at 5-second intervals on 100% of inference-path switches; 24-hour retention; per-class threshold alerting supported.
2. **Partial Compliance:** Per-class metrics available but export interval exceeds 5 seconds, or coverage is less than 100%, or alerting is not per-class.
3. **Non-Compliance:** Only aggregate port-level metrics available, or no per-class monitoring exists for inference traffic.

## Dependencies

- REQ-INF-QOS-001

## References

- RFC 9232 — Network Telemetry Framework
- `research/topics/streaming-telemetry.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
