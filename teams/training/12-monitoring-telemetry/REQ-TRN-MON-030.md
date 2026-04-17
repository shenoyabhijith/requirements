# Requirement: REQ-TRN-MON-030

## Title

Environmental and Power Telemetry for Hotspot Detection

## Requirement Statement

Training pods **SHALL** include sufficient environmental and power telemetry to detect localized hotspots, load imbalances, and abnormal load behavior at the individual rack level, with temperature sensors reporting at intervals of 30 seconds or less and power sensors reporting at intervals of 10 seconds or less.

## Rationale

High-density GPU racks in training pods generate significant and variable heat loads. Localized hotspots and power imbalances can cause thermal throttling or protective shutdowns that stall training jobs. Rack-level environmental and power telemetry at frequent intervals enables operators to identify and address localized conditions before they impact GPU performance or trigger cascading failures.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Temperature sensor interval | 30 seconds or less |
| Power sensor interval | 10 seconds or less |
| Spatial granularity | Individual rack level at minimum |
| Temperature measurement points | Inlet air, outlet air, and coolant (where liquid cooling is deployed) per rack |
| Power measurement points | Per-rack power draw in kW, per-PDU load, and per-circuit breaker load |
| Anomaly detection | Automated identification of values deviating more than 10% from pod-level average |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates rack-level temperature and power telemetry at the specified intervals with automated anomaly detection for hotspots and load imbalances, covering all measurement points.
2. **Partial Compliance:** Vendor provides environmental or power telemetry but not both, or granularity is coarser than rack-level, or sensor intervals exceed specified thresholds.
3. **Non-Compliance:** Vendor cannot provide rack-level environmental or power telemetry, or collection is manual only.

## Dependencies

- REQ-TRN-MON-025
- REQ-TRN-MON-024

## References

- ASHRAE TC 9.9 Thermal Guidelines for Data Processing Environments
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
