# Requirement: REQ-INF-MON-004

## Title

Infrastructure Telemetry Export at 10-Second Intervals

## Requirement Statement

The inference environment **SHALL** export telemetry for rack power consumption, cooling status, network interface utilization, path health, and environmental conditions (inlet temperature, humidity) at intervals of 10 seconds or less using a push-based streaming protocol.

## Rationale

Inference workloads are sensitive to thermal throttling and power fluctuations, which can reduce GPU throughput and increase response latency. Exporting infrastructure telemetry at 10-second intervals provides sufficient resolution to correlate environmental events with service degradation. Push-based streaming ensures data reaches the collector without the scalability limitations of polling-based approaches at 20,000-GPU scale.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum telemetry export interval | 10 seconds |
| Rack power metrics | Per-rack aggregate power consumption in watts |
| Cooling metrics | Fan speed (RPM), inlet temperature (degrees Celsius) |
| Network utilization metrics | Per-port ingress and egress utilization as percentage of line rate |
| Path health metrics | BFD session state, ECMP path availability |
| Environmental metrics | Inlet temperature (degrees Celsius), relative humidity (percent) |
| Transport protocol | Push-based streaming (gNMI or equivalent) |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates streaming export of all specified metrics at intervals of 10 seconds or less using a push-based protocol, with data available to the central collector within 15 seconds of measurement.
2. **Partial Compliance:** Vendor exports most specified metrics at 10-second intervals but uses polling for one or more metric categories, or export interval exceeds 10 seconds for environmental metrics.
3. **Non-Compliance:** Vendor relies solely on SNMP polling, or cannot export the specified metrics at intervals shorter than 60 seconds.

## Dependencies

- REQ-INF-MON-001

## References

- OpenConfig gNMI Specification
- RFC 9232 (Network Telemetry Framework)
- RFC 8641 (Subscription to YANG Notifications)
- `research/topics/streaming-telemetry.md`
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
