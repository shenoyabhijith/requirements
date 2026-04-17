# Requirement: REQ-TRN-PWR-009

## Title

Cooling Capacity for Heat Rejection of Dense GPU Clusters Under Sustained Load

## Requirement Statement

The cooling system **SHALL** be capable of rejecting the full thermal load of all GPU compute racks operating at sustained 100% GPU utilization for a minimum of 72 continuous hours, without any rack inlet temperature exceeding the ASHRAE A1 recommended envelope upper limit of 27°C (80.6°F).

## Rationale

Large-scale AI training jobs run continuously for days or weeks at near-maximum GPU utilization. Unlike general-purpose datacenter workloads that exhibit significant load variation, GPU training clusters generate sustained, near-constant heat output. Cooling systems must be sized for this sustained peak, not for average or transient loads, to prevent thermal throttling that degrades job completion time and GPU utilization.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Sustained load duration | Minimum 72 continuous hours at 100% GPU utilization |
| Maximum rack inlet temperature | 27°C (80.6°F) per ASHRAE A1 recommended envelope |
| Maximum rack inlet humidity | 60% relative humidity per ASHRAE A1 recommended envelope |
| Cooling capacity per GPU rack | Matched to rack power rating (minimum 1:1 kW electrical to kW thermal rejection) |
| Ambient design temperature | Cooling plant sized for local 0.4% annual dry-bulb design temperature |
| Cooling headroom | Minimum 15% above measured peak thermal output |
| Design conditions | Worst-case ASHRAE 0.4% design dry-bulb temperature, not average conditions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates through thermal modeling or commissioning test data that all rack inlet temperatures remain at or below 27°C during 72 continuous hours of 100% GPU utilization, with cooling plant sized for the local 0.4% annual design temperature.
2. **Partial Compliance:** Vendor meets the temperature requirement for shorter durations (less than 72 hours) or under less than 100% GPU utilization, or cooling plant is sized for a less conservative design temperature.
3. **Non-Compliance:** Vendor cannot demonstrate that rack inlet temperatures remain within the ASHRAE A1 recommended envelope under sustained full load, or cooling capacity is sized for average rather than peak load.

## Dependencies

- REQ-TRN-PWR-004
- REQ-TRN-PWR-010
- REQ-TRN-PWR-014

## References

- ASHRAE TC 9.9, Thermal Guidelines for Data Processing Environments, 5th Edition
- ASHRAE 90.4, Energy Standard for Data Centers
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
