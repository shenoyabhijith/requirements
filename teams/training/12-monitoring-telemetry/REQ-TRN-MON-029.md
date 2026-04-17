# Requirement: REQ-TRN-MON-029

## Title

Monitoring Coverage Loss Alarm

## Requirement Statement

Any loss of monitoring coverage for critical training infrastructure — including network switches, power distribution, cooling systems, and environmental sensors — **SHALL** generate an alarm within 60 seconds of the coverage loss event.

## Rationale

If the monitoring system itself fails silently, operators lose visibility into infrastructure conditions without knowing it. During long-duration training runs, undetected monitoring gaps can mask developing problems that eventually cause job failures. Alerting within 60 seconds of coverage loss ensures operators are aware of blind spots and can take corrective action before unmonitored conditions cause training disruptions.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum alarm latency | 60 seconds from loss of monitoring coverage |
| Coverage scope | Network switches, power distribution units, cooling systems, environmental sensors |
| Alarm delivery | Independent alerting path that does not depend on the failed monitoring channel |
| Heartbeat mechanism | Monitored devices or collectors emit periodic heartbeats; absence triggers alarm |
| Heartbeat interval | 30 seconds or less |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates automatic alarm generation within 60 seconds when monitoring coverage is lost for any critical training infrastructure component, using a heartbeat mechanism with an independent alerting path.
2. **Partial Compliance:** Vendor generates alarms for monitoring loss but exceeds the 60-second threshold, or the alarm path depends on the same channel that failed.
3. **Non-Compliance:** Vendor has no mechanism to detect or alert on loss of monitoring coverage.

## Dependencies

- REQ-TRN-MON-021
- REQ-TRN-MON-023

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
