# Requirement: REQ-INF-MON-013

## Title

Real-Time Operations Dashboards with 10-Second Refresh

## Requirement Statement

Inference monitoring **SHOULD** provide real-time dashboards for operations personnel responsible for uptime and customer-facing service delivery, with dashboard refresh intervals of 10 seconds or less, displaying at minimum: service block health summary, active alarm count by severity, top 10 highest-utilization links, and per-service-zone availability status.

## Rationale

Operations teams managing inference services need immediate situational awareness to maintain uptime commitments. Dashboards with 10-second refresh intervals provide near-real-time visibility without requiring operators to query individual devices. Standardized dashboard views reduce cognitive load during incidents and ensure consistent operational practices across shift changes.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum dashboard refresh interval | 10 seconds |
| Required dashboard views | Service block health, active alarms by severity, top 10 link utilization, per-zone availability |
| Concurrent dashboard users | Minimum 20 simultaneous users without degradation |
| Dashboard access | Role-based access with read-only and administrative views |
| Historical playback | Dashboard shall support replay of historical data for post-incident review |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates dashboards with all required views, 10-second refresh intervals, support for 20 concurrent users, role-based access, and historical playback capability.
2. **Partial Compliance:** Vendor provides dashboards with some required views but refresh interval exceeds 10 seconds, or supports fewer than 20 concurrent users.
3. **Non-Compliance:** Vendor provides no real-time dashboard capability, or dashboards update only on manual refresh.

## Dependencies

- REQ-INF-MON-001
- REQ-INF-MON-010

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
