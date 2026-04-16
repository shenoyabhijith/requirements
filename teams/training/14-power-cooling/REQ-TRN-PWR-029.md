# Requirement: REQ-TRN-PWR-029

## Title

Airflow Containment and Liquid Cooling Distribution for Consistent Thermal Performance

## Requirement Statement

The facility **SHALL** implement hot-aisle or cold-aisle containment for all air-cooled equipment rows, and **SHALL** provide liquid cooling distribution with supply temperature controlled to within ±1°C of setpoint at every distribution point, ensuring consistent thermal performance across all rack positions within a training pod.

## Rationale

Large training clusters require predictable and uniform cooling delivery to maintain GPU performance consistency across thousands of nodes. Without physical airflow containment, hot-air recirculation creates localized temperature exceedances that reduce GPU clock speeds in affected racks. Liquid cooling distribution with tight temperature control ensures that every GPU node receives coolant at the same quality, preventing performance variability within a single training job that spans an entire pod.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Airflow containment | Hot-aisle or cold-aisle containment **SHALL** be implemented for all air-cooled rows |
| Liquid cooling supply temperature tolerance | ±1°C of setpoint at every distribution point |
| Liquid cooling supply temperature range | 15°C to 35°C adjustable setpoint per ASHRAE W1–W4 classes |
| Containment effectiveness | Bypass airflow **SHALL NOT** exceed 10% of total supply airflow |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor implements containment for all air-cooled rows with bypass airflow under 10%, and liquid cooling supply temperature controlled within ±1°C at all distribution points.
2. **Partial Compliance:** Vendor implements containment but bypass airflow exceeds 10%, or liquid cooling temperature control exceeds ±1°C at some distribution points.
3. **Non-Compliance:** Vendor does not implement airflow containment, or liquid cooling supply temperature varies by more than ±3°C across distribution points.

## Dependencies

- REQ-TRN-PWR-026
- REQ-TRN-PWR-030

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- ASHRAE TC 9.9 — Liquid Cooling Guidelines for Datacom Equipment Centers
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
