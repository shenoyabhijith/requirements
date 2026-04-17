# Requirement: REQ-TRN-FIRE-013

## Title

Fire Design Addresses Both Production Halls and Expansion Areas

## Requirement Statement

The fire protection design **SHALL** address both active production halls and designated expansion areas, and **SHALL** ensure that expansion areas have at least pre-installed detection and alarm infrastructure prior to construction activity, with full suppression and life safety systems commissioned before any expansion area is occupied or energized.

## Rationale

Expansion areas in a GPU datacenter transition through multiple phases: empty shell, active construction, equipment installation, and production operation. Fire and life safety protection must be present at each phase appropriate to the hazard level. Pre-installed detection in expansion areas provides early warning during construction, when fire risk from hot work, temporary wiring, and combustible materials is elevated.

## Category

- **Domain:** Fire Protection
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Expansion area pre-installation | Smoke detection and alarm notification installed before construction activity begins in expansion areas |
| Suppression commissioning | Full suppression operational before any expansion area is occupied or energized |
| Life safety commissioning | Egress, emergency lighting, and exit signage operational before any expansion area is occupied |
| Separation during construction | Minimum 2-hour fire-rated separation maintained between active production and expansion under construction |
| Expansion area monitoring | Detection in expansion areas monitored at the same attended location as production areas |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Expansion areas have pre-installed detection and alarm before construction begins; full suppression and life safety systems are commissioned before occupancy or energization; fire-rated separation is maintained during construction; and expansion area alarms are monitored centrally.
2. **Partial Compliance:** Detection is installed in expansion areas but suppression commissioning occurs after initial equipment energization, or fire-rated separation is less than 2 hours.
3. **Non-Compliance:** Expansion areas lack detection during construction, or suppression and life safety systems are not commissioned before occupancy.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-002
- REQ-TRN-FIRE-004
- REQ-TRN-FIRE-009

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 241: Standard for Safeguarding Construction, Alteration, and Demolition Operations
- International Building Code (IBC)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
