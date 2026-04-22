# Requirement: REQ-TRN-FIRE-012

## Title

Fire-Rated Penetration Seals for All Rated Assemblies

## Requirement Statement

All penetrations through fire-rated walls, floors, and ceilings (including cable, conduit, pipe, and duct penetrations) **SHALL** be sealed with listed firestop systems that restore the original fire-resistance rating of the assembly, and all penetration seals **SHALL** be documented in a firestop management log that records location, seal type, rating, and installation date.

## Rationale

Unsealed or improperly sealed penetrations compromise the integrity of fire-rated barriers, allowing fire, smoke, and toxic gases to propagate between fire zones. In a phased-construction GPU datacenter, penetrations are created frequently as new cable pathways and services are added. A documented firestop management program ensures that each penetration is tracked and sealed, preserving zone isolation and life safety.

## Category

- **Domain:** Fire Protection
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Firestop system listing | All firestop systems **SHALL** be tested and listed to ASTM E814 (UL 1479) with F and T ratings matching or exceeding the assembly rating |
| Documentation | Firestop management log maintained for 100% of penetrations through rated assemblies |
| Inspection frequency | All firestop seals inspected within 30 days of installation and re-inspected annually |
| Seal restoration timeline | Any compromised or incomplete firestop seal restored within 72 hours of identification |
| Photo documentation | Each firestop installation photographed before and after sealing for the management log |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All penetrations through rated assemblies are sealed with listed firestop systems matching the assembly rating; a firestop management log is maintained with location, seal type, rating, installation date, and photographs; inspections occur within 30 days of installation and annually thereafter.
2. **Partial Compliance:** Firestop seals are installed but the management log is incomplete, or annual inspections are not documented.
3. **Non-Compliance:** Penetrations through rated assemblies are unsealed or sealed with non-listed materials, or no firestop management program exists.

## Dependencies

- REQ-TRN-FIRE-004

## References

- ASTM E814: Standard Test Method for Fire Tests of Penetration Firestop Systems
- UL 1479: Standard for Fire Tests of Through-Penetration Firestops
- International Building Code (IBC), Section 714 (Penetrations)
- NFPA 75: Standard for the Fire Protection of Information Technology Equipment

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
