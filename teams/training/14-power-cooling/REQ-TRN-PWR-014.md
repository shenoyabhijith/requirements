# Requirement: REQ-TRN-PWR-014

## Title

Airflow Management, Containment, Coolant Distribution, Redundancy, and Maintenance Access

## Requirement Statement

The cooling system **SHALL** implement hot-aisle or cold-aisle containment for all air-cooled rack rows, **SHALL** provide redundant coolant distribution paths for all liquid-cooled zones, and **SHALL** include maintenance bypass valves and service access clearances of at least 1.2 meters (4 feet) on serviceable sides of all cooling equipment.

## Rationale

Uncontained airflow in high-density GPU environments leads to hot-air recirculation that raises inlet temperatures and causes thermal throttling. For liquid-cooled deployments, a single coolant distribution path creates a single point of failure that can overheat an entire cooling zone. Adequate service clearances and bypass valves ensure that maintenance activities do not require production shutdown, supporting the continuous operation required by long-running training jobs.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Containment type | Hot-aisle or cold-aisle containment for all air-cooled rows |
| Containment effectiveness | Minimum 80% reduction in bypass airflow compared to open configuration |
| Coolant distribution redundancy | Dual supply and return paths per liquid-cooled zone |
| Maintenance bypass valves | Installed on all CDU and cooling unit connections |
| Service access clearance | Minimum 1.2 m (4 ft) on serviceable sides of cooling equipment |
| Blanking panels | Required in all unused rack unit positions |
| Coolant temperature tolerance | Supply coolant temperature maintained within ±1°C of setpoint for liquid-cooled systems |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor implements containment on all air-cooled rows with documented bypass airflow reduction of at least 80%, provides dual coolant distribution paths for liquid-cooled zones, installs bypass valves on all CDU connections, maintains 1.2 m service clearance, and requires blanking panels in unused rack positions.
2. **Partial Compliance:** Vendor implements containment but does not achieve 80% bypass reduction, or liquid-cooled zones have single coolant distribution paths with bypass valves.
3. **Non-Compliance:** No containment is implemented, or liquid-cooled zones have single distribution paths without bypass capability, or service clearances are less than 1.2 m.

## Dependencies

- REQ-TRN-PWR-009
- REQ-TRN-PWR-010
- REQ-TRN-PWR-017

## References

- ASHRAE TC 9.9, Thermal Guidelines for Data Processing Environments
- ASHRAE TC 9.9, Liquid Cooling Guidelines for Datacom Equipment Centers
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
