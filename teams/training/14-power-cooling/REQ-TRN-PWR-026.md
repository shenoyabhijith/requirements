# Requirement: REQ-TRN-PWR-026

## Title

Cooling Capacity for Sustained Peak Thermal Output Across Training Pods

## Requirement Statement

The cooling infrastructure **SHALL** provide heat rejection capacity sufficient to remove 100% of the peak thermal output from all GPU compute nodes, network equipment, and storage systems operating simultaneously at full load across every training pod, row, and hall, with a minimum of 15% additional cooling headroom above the aggregate peak thermal load.

## Rationale

Training workloads produce sustained peak thermal loads across entire pods and halls simultaneously, unlike mixed workloads that exhibit statistical diversity. Cooling systems sized to average thermal output will experience temperature exceedances during sustained training runs, leading to thermal throttling of GPUs, increased error rates, and premature hardware degradation. The 15% headroom accounts for measurement uncertainty and short-term transient peaks above nameplate.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Cooling capacity baseline | 100% of aggregate peak thermal output from all equipment at full load |
| Cooling headroom | Minimum 15% above aggregate peak thermal load |
| Scope of coverage | Every training pod, row, and hall independently cooled to specification |
| Inlet air temperature under full load | **SHALL NOT** exceed ASHRAE A1 recommended envelope (27°C / 80.6°F) at any rack inlet |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates cooling capacity at 115% or more of aggregate peak thermal load, with rack inlet temperatures within ASHRAE A1 limits under sustained full-load conditions across all pods and halls.
2. **Partial Compliance:** Vendor provides cooling capacity at or above peak load but below 115%, or some rack positions exceed ASHRAE A1 inlet temperatures under sustained full load.
3. **Non-Compliance:** Vendor cooling capacity is below aggregate peak thermal load, or inlet temperatures exceed ASHRAE A1 allowable envelope under full load.

## Dependencies

- REQ-TRN-PWR-021
- REQ-TRN-PWR-028

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- ASHRAE 90.4 — Energy Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
