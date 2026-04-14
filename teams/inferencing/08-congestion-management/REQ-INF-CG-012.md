# Requirement: REQ-INF-CG-012

## Title

Per-Class Congestion Visibility for QoS-Differentiated Traffic

## Requirement Statement

Congestion monitoring **SHALL** include per-class or per-priority visibility where QoS differentiation is used, with congestion counters broken down by traffic class on every port that implements QoS policies.

## Rationale

Aggregate port-level congestion counters cannot distinguish whether congestion affects the real-time inference class, the batch inference class, or the management class. When QoS differentiation assigns traffic to separate queues with different priorities, the monitoring system must report congestion state per class so that operators can determine which class is experiencing degradation. Without per-class visibility, an operator cannot tell whether a latency spike is caused by inference queue congestion or management traffic filling a shared buffer.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Per-class counters | Queue depth, ECN marks, drops, and PFC pauses reported per traffic class on every QoS-enabled port |
| Class identification | Counters labeled by traffic class name or DSCP/priority value |
| Export format | Counters exportable via gNMI, SNMP, or REST API at the same interval as port-level counters |
| Alerting | Per-class threshold-based alerting supported (e.g., alert when inference class queue depth exceeds 60%) |

## Compliance Criteria

1. **Full Compliance:** Per-class congestion counters (depth, ECN, drops, PFC) are available on every QoS-enabled port; counters are labeled by class; export matches port-level counter interval; per-class alerting is supported.
2. **Partial Compliance:** Per-class counters are available but only on leaf switches (not spines), or per-class alerting is not supported.
3. **Non-Compliance:** Only aggregate port-level counters are available, or per-class visibility is not supported.

## Dependencies

- REQ-INF-CG-011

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
