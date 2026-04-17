# Requirement: REQ-TRN-MON-025

## Title

Sustained High-Load Monitoring for Electrical and Cooling Systems

## Requirement Statement

Training environments **SHALL** include monitoring for sustained high-load operation across electrical and cooling systems, with alerts generated when utilization exceeds 80% of rated capacity on any monitored component.

## Rationale

Training workloads drive sustained, near-maximum power draw and heat dissipation for extended periods. Unlike bursty inferencing loads, training runs maintain high utilization continuously. Alerting at 80% of rated capacity provides operators with a margin to take preventive action — such as load redistribution or cooling adjustments — before electrical or thermal limits cause protective shutdowns or throttling that would interrupt training jobs.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Alert threshold | 80% of rated capacity |
| Monitored electrical components | PDUs, bus bars, circuit breakers, UPS systems |
| Monitored cooling components | CRAH/CRAC units, coolant distribution units, liquid cooling loops, fan assemblies |
| Sustained load detection | Alert triggers when utilization remains above 80% for 60 seconds or more |
| Alert escalation | Configurable escalation at 90% and 95% of rated capacity |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates continuous monitoring of all specified electrical and cooling components with configurable threshold alerts at 80%, 90%, and 95% of rated capacity, triggered after sustained operation above the threshold for 60 seconds or more.
2. **Partial Compliance:** Vendor monitors some but not all specified components, or alert thresholds are not configurable, or sustained-load detection logic is absent.
3. **Non-Compliance:** Vendor cannot monitor electrical and cooling system utilization or cannot generate threshold-based alerts.

## Dependencies

- REQ-TRN-MON-021
- REQ-TRN-MON-026

## References

- ASHRAE TC 9.9 Thermal Guidelines for Data Processing Environments
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
