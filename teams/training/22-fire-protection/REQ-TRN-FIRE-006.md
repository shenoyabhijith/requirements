# Requirement: REQ-TRN-FIRE-006

## Title

Suppression Methods Minimize Life Safety Risk and Collateral Damage

## Requirement Statement

The automatic fire suppression system **SHALL** use suppression agents and methods that minimize life safety risk to personnel and collateral damage to electronic equipment, and **SHALL NOT** use water-based sprinkler systems as the primary suppression method in spaces containing energized GPU compute equipment or critical electrical distribution unless a risk analysis demonstrates that clean agent or gaseous suppression is impractical for the specific space.

## Rationale

Water-based suppression causes extensive collateral damage to high-density electronic equipment and can create electrical safety hazards in energized environments. Clean agent suppression systems (governed by NFPA 2001) protect equipment while maintaining personnel safety when designed with proper concentration limits, discharge timing, and room integrity. Minimizing collateral damage preserves infrastructure availability and reduces recovery time after a fire event.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Primary suppression agent | Clean agent per NFPA 2001 (e.g., FK-5-1-12, HFC-227ea, or inert gas) in GPU compute and critical electrical spaces |
| Agent concentration safety | Agent concentration **SHALL NOT** exceed the NOAEL (No Observed Adverse Effect Level) for occupied spaces |
| Discharge time | Agent discharge completed within 10 seconds for halocarbon agents or 60 seconds for inert gas agents per NFPA 2001 |
| Room integrity | Protected enclosures **SHALL** maintain agent concentration at design level for a minimum of 10 minutes |
| Pre-discharge alarm | Minimum 30-second pre-discharge alarm with audible and visible notification in all affected spaces |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Clean agent suppression per NFPA 2001 is the primary suppression method in GPU compute and critical electrical spaces; agent concentration does not exceed NOAEL; discharge time and hold time meet NFPA 2001 requirements; and pre-discharge alarm provides at least 30 seconds of notification.
2. **Partial Compliance:** Clean agent suppression is provided in some but not all required spaces, or room integrity testing shows hold time below 10 minutes.
3. **Non-Compliance:** Water-based sprinkler is the primary suppression method in GPU compute spaces with no risk analysis justification, or no automatic suppression is provided.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-004

## References

- NFPA 2001: Standard on Clean Agent Fire Extinguishing Systems
- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
