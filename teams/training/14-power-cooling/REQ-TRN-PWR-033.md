# Requirement: REQ-TRN-PWR-033

## Title

Electrical and Thermal Telemetry Granularity for Abnormal Load Detection

## Requirement Statement

The facility **SHALL** provide per-rack electrical metering (voltage, current, power, and power factor) and per-rack thermal monitoring (inlet temperature, exhaust temperature, and coolant supply/return temperature where applicable) with a polling interval of 30 seconds or less, and **SHALL** generate automated alerts when any parameter deviates by more than 10% from its rolling 1-hour baseline.

## Rationale

Training workloads produce highly predictable power and thermal profiles during steady-state operation. Deviations from baseline indicate hardware faults, cooling failures, or abnormal GPU behavior that, if undetected, can cascade into broader equipment damage or training job failures. Granular telemetry with automated alerting enables operators to identify and isolate faults before they impact job completion time or damage hardware.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Electrical metering scope | Per-rack: voltage, current, power (kW), and power factor |
| Thermal monitoring scope | Per-rack: inlet temperature, exhaust temperature, coolant supply/return temperature |
| Polling interval | 30 seconds or less |
| Alert threshold | Automated alert when any parameter deviates more than 10% from rolling 1-hour baseline |
| Data retention | Minimum 90 days of historical telemetry at full resolution |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates per-rack electrical and thermal metering at 30-second or finer intervals, automated alerting on 10% deviation from baseline, and 90-day data retention at full resolution.
2. **Partial Compliance:** Vendor provides metering but at intervals exceeding 30 seconds, or alerting is manual rather than automated, or data retention is less than 90 days.
3. **Non-Compliance:** Vendor cannot provide per-rack metering, lacks automated alerting capability, or monitoring intervals exceed 5 minutes.

## Dependencies

- REQ-TRN-PWR-028

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- IEEE 1159 — Recommended Practice for Monitoring Electric Power Quality
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
