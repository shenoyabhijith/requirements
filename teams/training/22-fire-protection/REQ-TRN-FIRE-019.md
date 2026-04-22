# Requirement: REQ-TRN-FIRE-019

## Title

Suppression Strategy Avoids Unnecessary Risk to Adjacent Live Training Infrastructure

## Requirement Statement

The suppression strategy for training areas **SHALL** be designed so that suppression activation in one fire zone does not cause collateral damage, environmental disruption, or forced shutdown of GPU compute equipment in adjacent zones, and suppression agent discharge **SHALL NOT** migrate to adjacent zones in concentrations exceeding 10% of the NOAEL for the agent in use.

## Rationale

Training workloads run continuously for extended periods. Suppression activation that disrupts adjacent live zones can terminate multiple training jobs beyond the zone of origin, multiplying the operational impact. Agent migration, pressure transients, or automatic power shutdowns that extend beyond the affected zone create unnecessary losses. Containing suppression effects to the affected zone preserves adjacent training capacity and minimizes recovery time.

## Category

- **Domain:** Fire Protection
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Agent migration limit | Agent concentration in adjacent zones **SHALL NOT** exceed 10% of the NOAEL |
| Pressure transient control | Suppression discharge **SHALL NOT** cause pressure transients exceeding 0.1 psi in adjacent zones |
| Power shutdown scope | Automatic electrical disconnect triggered by suppression **SHALL** be limited to the affected fire zone only |
| HVAC isolation scope | HVAC shutdown on suppression activation limited to the affected zone; adjacent zone HVAC continues operation |
| Discharge notification | Adjacent zones receive visual notification of suppression discharge in a neighboring zone within 30 seconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Suppression activation is contained to the affected zone; agent migration to adjacent zones stays below 10% NOAEL; pressure transients do not exceed 0.1 psi in adjacent zones; power and HVAC shutdowns are zone-limited; and adjacent zones receive visual notification within 30 seconds.
2. **Partial Compliance:** Suppression is generally zone-contained but power or HVAC shutdowns extend to adjacent zones, or agent migration testing has not been performed.
3. **Non-Compliance:** Suppression activation causes forced shutdown or environmental disruption in adjacent training zones.

## Dependencies

- REQ-TRN-FIRE-006
- REQ-TRN-FIRE-018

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
