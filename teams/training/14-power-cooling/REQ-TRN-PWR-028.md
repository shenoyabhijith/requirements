# Requirement: REQ-TRN-PWR-028

## Title

Prevention of Thermal Instability, Hotspots, and Cooling Imbalance During Prolonged Training

## Requirement Statement

The cooling system **SHALL** prevent thermal hotspots, temperature stratification, and cooling imbalance such that the temperature differential between any two rack inlet positions within the same pod or hall **SHALL NOT** exceed 5°C (9°F) during sustained full-load training operation, and no individual rack inlet **SHALL** exceed the ASHRAE A1 recommended upper limit.

## Rationale

Prolonged training runs at full GPU utilization produce spatially uniform heat loads that expose any cooling imbalance as persistent hotspots. Temperature differentials across rack inlets indicate uneven airflow distribution or cooling capacity mismatch, which causes localized thermal throttling, accelerated component aging, and inconsistent GPU performance within a training job. Maintaining tight thermal uniformity ensures predictable GPU clock speeds and consistent job completion times across the cluster.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum inlet temperature differential within a pod/hall | 5°C (9°F) between any two rack inlet positions |
| Maximum individual rack inlet temperature | ASHRAE A1 recommended upper limit (27°C / 80.6°F) |
| Measurement frequency | Temperature monitoring at intervals of 60 seconds or less per rack position |
| Sustained operation condition | Requirements apply during continuous full-load training operation of 24 hours or more |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates inlet temperature differential within 5°C across all rack positions in a pod/hall during sustained full-load operation, with all inlets within ASHRAE A1 limits and monitoring at 60-second or finer intervals.
2. **Partial Compliance:** Vendor meets ASHRAE A1 inlet limits but inlet differentials exceed 5°C in some locations, or monitoring intervals exceed 60 seconds.
3. **Non-Compliance:** Vendor cannot prevent rack inlets from exceeding ASHRAE A1 limits during sustained full-load operation, or temperature differentials exceed 8°C.

## Dependencies

- REQ-TRN-PWR-009
- REQ-TRN-PWR-014

## References

- ASHRAE TC 9.9 (Thermal Guidelines for Data Processing Environments)
- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- ASHRAE 90.4 (Energy Standard for Data Centers)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
