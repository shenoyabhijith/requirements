# Requirement: REQ-TRN-FIRE-011

## Title

Fire Protection Systems Accessible for Maintenance, Testing, and Inspection

## Requirement Statement

All fire protection system components, including detection devices, suppression agent containers, control panels, piping, and manual pull stations, **SHALL** be installed in locations that provide unobstructed physical access for maintenance, testing, and inspection, and **SHALL** be accessible without requiring shutdown of adjacent GPU compute equipment or removal of permanent infrastructure.

## Rationale

Fire protection systems require periodic inspection, testing, and maintenance per NFPA 25 and NFPA 72 to remain reliable. In high-density GPU environments, equipment layout can obstruct access to fire protection components. Ensuring accessibility without equipment shutdown prevents the trade-off between fire system maintenance and operational availability, enabling both life safety compliance and continuous GPU workload operation.

## Category

- **Domain:** Fire Protection
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Access clearance | Minimum 36 inches of unobstructed clearance around all fire protection control panels and suppression agent containers |
| Detection device access | All detection devices accessible from floor level or standard-height platforms (maximum 12 feet) without scaffolding |
| Manual pull station access | Unobstructed path within 5 feet of each manual pull station at all times |
| Valve accessibility | All fire protection control valves accessible without equipment shutdown |
| Testing frequency support | Layout supports semi-annual or annual testing cycles per NFPA 72 and NFPA 25 without operational disruption |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All fire protection components meet specified access clearances; detection devices are accessible without scaffolding; control valves and pull stations are unobstructed; and maintenance can be performed without shutting down adjacent compute equipment.
2. **Partial Compliance:** Most components are accessible but some detection devices or valves require temporary equipment relocation or scaffolding for access.
3. **Non-Compliance:** Fire protection components are installed behind permanent infrastructure, or access requires shutdown of compute equipment.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-005
- REQ-TRN-FIRE-006

## References

- NFPA 72: National Fire Alarm and Signaling Code (Inspection, Testing, and Maintenance chapters)
- NFPA 25: Standard for the Inspection, Testing, and Maintenance of Water-Based Fire Protection Systems
- NFPA 2001: Standard on Clean Agent Fire Extinguishing Systems
- NFPA 75: Standard for the Fire Protection of Information Technology Equipment

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
