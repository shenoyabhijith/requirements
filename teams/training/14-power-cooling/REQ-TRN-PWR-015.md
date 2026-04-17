# Requirement: REQ-TRN-PWR-015

## Title

Environmental Conditions Within Operating Tolerances Under All Approved Operating Modes

## Requirement Statement

The combined power and cooling system **SHALL** maintain environmental conditions within the ASHRAE A1 recommended envelope — dry-bulb temperature 18–27°C (64.4–80.6°F), relative humidity 20–80% non-condensing, and maximum dew point 17°C (62.6°F) — at all rack inlet locations under all approved operating modes, including normal operation, single-component failure, and economy-mode cooling.

## Rationale

GPU compute nodes and network switches are rated for specific environmental envelopes. Operating outside these limits risks thermal throttling, accelerated component degradation, and electrostatic discharge damage. The environmental envelope must be maintained not only during normal operation but also during degraded modes (single component failure) and energy-saving modes (economizer operation) to ensure continuous, reliable operation of training workloads.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Dry-bulb temperature range | 18–27°C (64.4–80.6°F) at rack inlet |
| Relative humidity range | 20–80% non-condensing at rack inlet |
| Maximum dew point | 17°C (62.6°F) |
| Operating modes covered | Normal, single-component failure, economy/economizer mode |
| Temperature measurement granularity | Sensors at top, middle, and bottom of every other rack, minimum |
| Maximum temperature excursion duration | 5 minutes above 27°C before corrective action initiates |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates through thermal modeling and sensor placement plan that all rack inlet locations remain within ASHRAE A1 recommended envelope under normal, single-failure, and economy-mode conditions, with corrective action initiating within 5 minutes of any excursion.
2. **Partial Compliance:** Vendor meets the envelope under normal operation but cannot demonstrate compliance under single-failure or economy-mode conditions, or temperature sensor granularity is insufficient.
3. **Non-Compliance:** Vendor cannot demonstrate compliance with ASHRAE A1 recommended envelope at all rack inlet locations, or no environmental monitoring plan is provided.

## Dependencies

- REQ-TRN-PWR-009
- REQ-TRN-PWR-014
- REQ-TRN-PWR-016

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
