# Requirement: REQ-TRN-PWR-016

## Title

Power and Cooling Telemetry Integrated into Site Monitoring Framework

## Requirement Statement

All power and cooling equipment **SHALL** export real-time telemetry — including voltage, current, power (kW), energy (kWh), temperature, humidity, coolant flow rate, and coolant pressure — to the site-wide monitoring framework via industry-standard protocols (Modbus TCP, BACnet/IP, or SNMP) at intervals of 30 seconds or less.

## Rationale

Visibility into power and cooling performance is essential for capacity planning, fault detection, and energy optimization in large AI clusters. Without integrated telemetry, operators cannot correlate infrastructure events with compute performance degradation, and capacity planners cannot validate sizing assumptions against actual load data. Real-time integration into the site monitoring framework enables automated alerting and trend analysis.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Telemetry interval | 30 seconds or less |
| Electrical metrics | Voltage (V), current (A), power (kW), energy (kWh), power factor per circuit |
| Thermal metrics | Supply/return air temperature (°C), rack inlet temperature (°C), humidity (%RH) |
| Liquid cooling metrics | Coolant flow rate (L/min), supply/return temperature (°C), pressure (kPa) |
| Supported protocols | Modbus TCP, BACnet/IP, or SNMP v2c/v3 |
| Data retention | Minimum 90 days at full resolution |
| Alert thresholds | Automated alerts when utilization exceeds 80% of rated capacity per circuit or cooling loop |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All power and cooling equipment exports the specified metrics at 30-second or shorter intervals via at least one of the specified protocols, with data retained at full resolution for a minimum of 90 days and integrated into the site monitoring framework.
2. **Partial Compliance:** Most equipment exports telemetry but some components lack protocol support or exceed the 30-second interval, or data retention is less than 90 days.
3. **Non-Compliance:** Power and cooling equipment does not export telemetry via standard protocols, or telemetry is not integrated into the site monitoring framework.

## Dependencies

- REQ-TRN-PWR-015
- REQ-TRN-PWR-019

## References

- ASHRAE Standard 135, BACnet (A Data Communication Protocol for Building Automation and Control Networks)
- IEEE Std 1815, Standard for Electric Power Systems Communications (DNP3)
- Modbus Organization, Modbus Application Protocol Specification
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
