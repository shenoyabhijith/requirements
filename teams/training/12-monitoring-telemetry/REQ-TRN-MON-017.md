# Requirement: REQ-TRN-MON-017

## Title

Consistent Naming Standards for Telemetry Points and Locations

## Requirement Statement

Telemetry point naming, sensor naming, rack naming, and location naming **SHALL** follow a documented and consistent standard.

## Rationale

At 20,000 GPU scale with tens of thousands of telemetry points, inconsistent naming makes it difficult to locate devices, correlate events, and automate responses. Operators must be able to determine a sensor's physical location, function, and hierarchy from its name alone. A documented naming standard also enables automated dashboards, programmatic queries, and reliable alarm routing, all of which are essential for efficient operation of large-scale training infrastructure.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Naming convention | Documented standard covering telemetry points, sensors, racks, and locations |
| Hierarchy encoding | Names encode site, building, hall, row, rack, and device where applicable |
| Uniqueness | Every telemetry point has a globally unique identifier |
| Character set | ASCII-printable characters, no spaces, consistent delimiter usage |
| Documentation | Published naming standard available to all operations and engineering staff |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a documented naming standard applied consistently across all telemetry points, sensors, racks, and locations, with hierarchy encoding, unique identifiers, and published documentation.
2. **Partial Compliance:** Vendor applies a naming convention to some but not all telemetry elements, or the convention is not formally documented.
3. **Non-Compliance:** Vendor uses ad hoc naming with no documented standard, or names are inconsistent across infrastructure domains.

## Dependencies

- REQ-TRN-MON-003
- REQ-TRN-MON-004

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
