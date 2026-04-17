# Requirement: REQ-TRN-MON-012

## Title

Sensor and Meter Placement for Representative Data

## Requirement Statement

Sensors, meters, and telemetry devices **SHALL** be installed in locations that produce representative and actionable operational data.

## Rationale

Poorly placed sensors can produce misleading readings that mask real problems or trigger false alarms. In AI training facilities, temperature sensors placed in cold aisles rather than hot aisles may not detect cooling failures; power meters installed upstream of distribution may miss branch circuit overloads. Sensor placement must be guided by engineering analysis to ensure that collected data accurately represents the conditions operators need to monitor and act upon.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Placement criteria | Engineering analysis documenting placement rationale |
| Temperature sensors | Hot aisle, cold aisle, and rack-level intake/exhaust locations |
| Power meters | Per-PDU, per-branch circuit, and aggregate feed levels |
| Environmental sensors | Representative locations per enclosed space |
| Placement validation | Commissioning verification of sensor accuracy at installed location |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides sensor placement documentation with engineering rationale, installs sensors at locations validated to produce representative data, and verifies accuracy during commissioning.
2. **Partial Compliance:** Vendor installs sensors in standard locations but lacks engineering documentation for placement rationale or commissioning validation.
3. **Non-Compliance:** Vendor provides no sensor placement plan or installs sensors in locations that do not produce representative operational data.

## Dependencies

- REQ-TRN-MON-006
- REQ-TRN-MON-008

## References

- ASHRAE Thermal Guidelines for Data Processing Environments
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
