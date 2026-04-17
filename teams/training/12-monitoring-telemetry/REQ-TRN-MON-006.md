# Requirement: REQ-TRN-MON-006

## Title

Required Monitoring Metric Categories

## Requirement Statement

The monitoring system **SHALL** capture electrical metrics, cooling metrics, environmental conditions, leak detection status, network health, and infrastructure fault conditions.

## Rationale

Each metric category protects against a distinct failure mode that can disrupt training workloads. Electrical metrics detect power quality and capacity issues; cooling metrics prevent thermal shutdowns; environmental sensors catch humidity and particulate problems; leak detection prevents equipment damage; network health metrics expose congestion and link failures; and fault conditions enable automated or rapid manual response. Omitting any category creates a blind spot that increases risk to GPU operations.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Electrical metrics | Voltage, current, power (kW), energy (kWh), power factor, harmonic distortion |
| Cooling metrics | Supply/return temperatures, flow rates, differential pressure, chiller/CDU status |
| Environmental conditions | Temperature, humidity, airflow, particulate levels |
| Leak detection | Presence, location, and severity of liquid leaks |
| Network health | Interface utilization, errors, drops, latency, BGP state, queue depth |
| Infrastructure faults | Alarm state, fault type, severity, and affected component |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates monitoring coverage across all six metric categories with specific metrics captured in each category as listed in technical parameters.
2. **Partial Compliance:** Vendor captures some but not all six metric categories, or provides only basic metrics within covered categories.
3. **Non-Compliance:** Vendor omits two or more metric categories or provides no structured metric collection.

## Dependencies

- REQ-TRN-MON-001
- REQ-TRN-MON-004

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
