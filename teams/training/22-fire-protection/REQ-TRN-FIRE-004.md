# Requirement: REQ-TRN-FIRE-004

## Title

Fire Protection Zoning Aligned with Building Layout, Equipment Density, and Construction Phasing

## Requirement Statement

The fire protection system **SHALL** establish fire zones that align with building structural separations, equipment density boundaries, and planned construction phases, and each fire zone **SHALL** be independently serviceable for detection, alarm, and suppression without disabling protection in adjacent zones.

## Rationale

Aligning fire zones with building layout and construction phasing prevents gaps in protection during expansion and limits the blast radius of a fire event. Independent zone operation ensures that maintenance, testing, or construction in one area does not degrade protection in zones housing active GPU workloads, preserving both life safety and operational continuity.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fire zone alignment | 1:1 correspondence between fire zones and building structural or rated separations |
| Zone independence | Each fire zone operable for detection, alarm, and suppression independent of all other zones |
| Construction phase isolation | Zones under construction isolated from active zones with no shared suppression piping or detection circuits |
| Minimum fire-rated separation | 2-hour fire-resistance-rated barriers between zones per NFPA 75 and IBC |
| Zone commissioning | Each zone individually testable and commissionable before equipment energization |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fire zone boundaries align with structural separations and construction phases; each zone operates independently for detection, alarm, and suppression; fire-rated separations meet or exceed 2-hour rating; and each zone is individually commissionable.
2. **Partial Compliance:** Fire zones exist but do not fully align with construction phases, or some zones share suppression or detection circuits.
3. **Non-Compliance:** No fire zoning plan exists, or zones cannot operate independently.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-012

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- International Building Code (IBC), Chapter 7 (Fire and Smoke Protection Features)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
