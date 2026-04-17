# Requirement: REQ-TRN-PSEC-004

## Title

Perimeter Security Controls

## Requirement Statement

The facility perimeter **SHALL** include physical barriers (fencing or walls at least 2.4 meters in height), controlled vehicle and pedestrian entry points, continuous video surveillance, intrusion detection sensors, and electronic access logging at all entry and exit points.

## Rationale

The facility perimeter is the first physical defense layer protecting infrastructure that supports 20,000 GPUs. Comprehensive perimeter controls deter unauthorized entry, provide early warning of intrusion attempts, and generate forensic evidence for incident investigation. Gaps in any single perimeter control increase the probability of undetected physical breach.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Perimeter barrier minimum height | 2.4 meters (8 feet) |
| Controlled entry points | 100% of vehicle and pedestrian gates |
| Surveillance coverage | 100% of perimeter boundary, no blind spots |
| Intrusion detection | Sensors on all perimeter barriers and entry points |
| Access log retention | Minimum 90 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates perimeter barriers at or above 2.4 meters, controlled entry at all gates, continuous surveillance with no blind spots, intrusion detection on all barriers and gates, and access logs retained for at least 90 days.
2. **Partial Compliance:** Vendor provides perimeter barriers and some surveillance but has coverage gaps, lacks intrusion detection on some segments, or retains logs for fewer than 90 days.
3. **Non-Compliance:** Vendor has no defined perimeter barrier, uncontrolled entry points, or no surveillance or intrusion detection.

## Dependencies

- REQ-TRN-PSEC-001

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-6 (Monitoring Physical Access)
- TIA-942-B — Section 5.3.1 (Site Selection and Perimeter Protection)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
