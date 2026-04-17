# Requirement: REQ-TRN-MON-013

## Title

Steady-State and Transient Event Visibility with 1-Second Sampling

## Requirement Statement

The design **SHALL** support visibility into both steady-state operating conditions and transient events with a minimum sampling resolution of 1 second for critical metrics.

## Rationale

AI training workloads generate bursty traffic patterns during collective operations (all-reduce, all-gather) that can cause transient congestion, PFC storms, and thermal spikes lasting only seconds. Coarse sampling intervals (30 seconds or more) miss these events entirely, leaving operators unable to diagnose GPU utilization drops or training job slowdowns. A 1-second minimum sampling resolution for critical metrics ensures that transient events are captured for analysis while steady-state monitoring provides baseline operational awareness.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Critical metric sampling resolution | 1 second or less |
| Steady-state metric sampling | Configurable, typically 10-30 seconds |
| Transient event capture | Sub-second events detectable through 1-second sampling or event-driven triggers |
| Critical metrics | Queue depth, buffer occupancy, PFC counters, ECN marks, power draw, temperature |
| Event-driven telemetry | ON_CHANGE subscriptions for state transitions (e.g., BGP session state) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 1-second or faster sampling for all critical metrics, configurable sampling for steady-state metrics, and event-driven telemetry for state transitions.
2. **Partial Compliance:** Vendor supports 1-second sampling for some but not all critical metrics, or event-driven telemetry is not available.
3. **Non-Compliance:** Vendor minimum sampling interval exceeds 1 second for critical metrics or supports only polling-based collection.

## Dependencies

- REQ-TRN-MON-005
- REQ-TRN-MON-006

## References

- RFC 9232 (Network Telemetry Framework)
- RFC 8641 (Subscription to YANG Notifications for Datastore Updates)
- OpenConfig gNMI Specification
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
