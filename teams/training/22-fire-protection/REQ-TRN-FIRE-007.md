# Requirement: REQ-TRN-FIRE-007

## Title

Fire Safety for High-Density Electrical Equipment, Liquid Cooling, Cable Concentrations, and Batteries

## Requirement Statement

The fire protection design **SHALL** address the specific fire hazards of high-density electrical distribution equipment (at or above 50 kW per rack), liquid cooling systems (including coolant distribution units and in-row or direct-to-chip cooling loops), concentrated cable pathways (horizontal and vertical), and battery energy storage systems, with detection, suppression, and containment measures appropriate to each hazard type.

## Rationale

Each of these equipment categories presents distinct fire hazards: high-density electrical loads increase arc-fault and thermal-runaway risk; liquid cooling introduces potential coolant leaks that may interact with electrical systems; concentrated cabling creates fuel load and fire-spread pathways; and lithium-based battery systems present thermal-runaway and off-gassing hazards. Tailored fire protection for each hazard type reduces the probability and severity of fire events in a large-scale GPU facility.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Electrical equipment threshold | Fire hazard mitigation required for all spaces with rack power density at or above 50 kW per rack |
| Liquid cooling protection | Leak detection and automatic isolation within 60 seconds for all coolant distribution piping in proximity to energized equipment |
| Cable pathway protection | Detection coverage for 100% of horizontal cable trays and vertical risers exceeding 10 feet in length |
| Battery room protection | Detection, suppression, ventilation, and gas monitoring per NFPA 855 for all battery energy storage spaces |
| Thermal runaway containment | Battery installations **SHALL** include thermal-runaway containment preventing propagation to adjacent cells or equipment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fire protection measures address all four hazard categories with detection, suppression, and containment appropriate to each; liquid cooling leak detection and isolation operates within 60 seconds; cable pathways have 100% detection coverage; and battery rooms meet NFPA 855 requirements.
2. **Partial Compliance:** Fire protection addresses some hazard categories but omits specific measures for one or more (e.g., cable pathways lack detection, or battery rooms lack gas monitoring).
3. **Non-Compliance:** Fire protection design does not differentiate hazard types, or high-density electrical and battery spaces lack tailored protection.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-005
- REQ-TRN-FIRE-006

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- NFPA 855: Standard for the Installation of Stationary Energy Storage Systems
- NFPA 2001: Standard on Clean Agent Fire Extinguishing Systems
- International Building Code (IBC)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
