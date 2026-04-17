# Requirement: REQ-TRN-EXP-008

## Title

Protection of Live Production from Dust, Vibration, Accidental Contact, and Pathway Disturbance During Expansion

## Requirement Statement

Live production infrastructure **SHALL** be protected from dust, vibration, accidental physical contact, and pathway disturbance throughout all expansion construction activities.

## Rationale

Construction activities generate airborne particulates, mechanical vibration, and physical traffic that can damage sensitive GPU compute nodes, optical interconnects, and cooling systems. Accidental contact with live cables or equipment can cause immediate outages affecting thousands of GPUs. Physical barriers, environmental controls, and access restrictions are essential to maintaining production availability during expansion.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Dust control | Temporary dust barriers **SHALL** maintain particulate levels at or below ISO 14644-1 Class 8 in all active production areas during construction |
| Vibration limit | Construction vibration **SHALL NOT** exceed 0.5 mm/s peak particle velocity at the nearest production equipment |
| Physical separation | Minimum 2-meter physical barrier between active construction zones and live production equipment |
| Pathway protection | All live cable pathways within 5 meters of construction activity **SHALL** be physically protected with rigid covers or barriers |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates dust control to ISO 14644-1 Class 8, vibration limits of 0.5 mm/s or less at production equipment, minimum 2-meter physical barriers, and rigid pathway protection for all live cables within 5 meters of construction.
2. **Partial Compliance:** Vendor addresses some but not all protection categories, or specified thresholds are not met for one or more categories.
3. **Non-Compliance:** Vendor has no documented plan to protect live production from construction impacts.

## Dependencies

- REQ-TRN-EXP-004

## References

- ISO 14644-1 — Cleanrooms and Associated Controlled Environments
- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
