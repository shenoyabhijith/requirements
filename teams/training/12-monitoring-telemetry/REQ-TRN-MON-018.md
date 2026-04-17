# Requirement: REQ-TRN-MON-018

## Title

Telemetry Points Documented in As-Built Records

## Requirement Statement

All installed telemetry points **SHALL** be reflected in as-built drawings, points schedules, and commissioning records.

## Rationale

Undocumented telemetry points become orphaned over time, leading to unknown sensors, unmonitored locations, and difficulty maintaining or replacing failed devices. As-built accuracy is critical at scale: with tens of thousands of sensors across a 20,000 GPU facility, operators must be able to map every telemetry point to its physical location, circuit, and function. Points schedules and commissioning records provide the baseline for ongoing maintenance and expansion planning.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| As-built drawings | All telemetry point locations shown on facility drawings |
| Points schedule | Comprehensive list of every telemetry point with type, location, range, and alarm thresholds |
| Commissioning records | Calibration data, installation date, and verification results for each point |
| Update requirement | As-built documents updated within 30 days of any telemetry point addition, removal, or relocation |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor delivers as-built drawings showing all telemetry point locations, a complete points schedule, and commissioning records for every installed sensor, with a documented process for updates within 30 days of changes.
2. **Partial Compliance:** Vendor provides as-built documentation for some but not all telemetry points, or lacks a formal update process.
3. **Non-Compliance:** Vendor does not provide as-built documentation for telemetry points, or documentation is significantly incomplete.

## Dependencies

- REQ-TRN-MON-012
- REQ-TRN-MON-017

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
