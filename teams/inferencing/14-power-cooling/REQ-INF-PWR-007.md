# Requirement: REQ-INF-PWR-007

## Title

Cooling Capacity for Average Operation and Peak Demand Events

## Requirement Statement

The cooling infrastructure **SHALL** be sized to reject 100% of peak thermal output from all installed equipment operating simultaneously at maximum load, with a minimum of 20% cooling headroom above peak thermal load, and **SHALL** operate efficiently across the full range from 40% to 100% of design thermal load without exceeding a power usage effectiveness (PUE) of 1.4 at any operating point.

## Rationale

Inferencing clusters must handle both average daily loads and peak demand events without thermal exceedances. Cooling headroom ensures that simultaneous peak demand across all service zones does not overwhelm cooling capacity. Efficient operation across the load range is important because inferencing workloads spend significant time at partial load, and excessive cooling energy waste at partial load increases operational cost without improving service quality.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Peak cooling capacity | 100% of aggregate peak thermal output from all installed equipment |
| Cooling headroom | Minimum 20% above aggregate peak thermal load |
| Operating load range | Efficient operation from 40% to 100% of design thermal load |
| PUE target | **SHALL NOT** exceed 1.4 at any operating point within the 40%-100% load range |
| Inlet temperature at peak load | **SHALL NOT** exceed ASHRAE A1 recommended upper limit (27°C / 80.6°F) |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 120% cooling capacity relative to peak thermal load, PUE at or below 1.4 across the 40%-100% load range, and ASHRAE A1 compliance at peak load.
2. **Partial Compliance:** Vendor provides adequate peak cooling capacity but PUE exceeds 1.4 at some operating points, or headroom is below 20%.
3. **Non-Compliance:** Vendor cooling capacity is insufficient for peak thermal load, or PUE exceeds 1.6 at any operating point.

## Dependencies

- REQ-INF-PWR-006

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- ASHRAE 90.4 — Energy Standard for Data Centers
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
