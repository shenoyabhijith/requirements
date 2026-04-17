# Requirement: REQ-INF-PWR-008

## Title

Prevention of Localized Thermal Stress Reducing Availability or Hardware Longevity

## Requirement Statement

The cooling system **SHALL** prevent localized thermal stress by maintaining the temperature differential between any two rack inlet positions within the same service zone to no more than 4°C (7.2°F), and **SHALL** ensure that no equipment operates above 80% of its manufacturer-specified maximum operating temperature during sustained peak inferencing load.

## Rationale

Localized hotspots cause uneven hardware aging and increase failure rates in affected racks, reducing service availability in those positions. Inferencing services distribute requests across GPU pools, so localized thermal degradation in any subset of racks degrades overall service quality. Maintaining tight thermal uniformity and keeping temperatures well below absolute maximums extends hardware lifespan and reduces unplanned replacement costs.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum inlet temperature differential within a service zone | 4°C (7.2°F) between any two rack inlet positions |
| Operating temperature margin | Equipment **SHALL NOT** operate above 80% of manufacturer-specified maximum operating temperature |
| Monitoring granularity | Per-rack inlet temperature sensors with readings at 60-second or finer intervals |
| Sustained load condition | Requirements apply during sustained peak inferencing load of 4 hours or more |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates inlet temperature differentials within 4°C across all rack positions in a service zone during sustained peak load, with all equipment operating below 80% of maximum rated temperature and monitoring at 60-second intervals.
2. **Partial Compliance:** Vendor meets temperature limits at most positions but some positions exceed 4°C differential, or monitoring intervals exceed 60 seconds.
3. **Non-Compliance:** Vendor cannot prevent hotspots exceeding 4°C differential across rack positions, or equipment operates above 80% of maximum rated temperature during sustained load.

## Dependencies

- REQ-INF-PWR-006
- REQ-INF-PWR-010

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
