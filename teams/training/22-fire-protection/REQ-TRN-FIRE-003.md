# Requirement: REQ-TRN-FIRE-003

## Title

Compliance with Fire Codes, Insurer Requirements, and Owner Risk Criteria

## Requirement Statement

The fire protection design **SHALL** comply with all applicable fire and building codes (including NFPA 75, NFPA 76, NFPA 2001, and the IBC), **SHALL** satisfy the loss-prevention requirements of the facility's property insurer, and **SHOULD** align with the owner's documented risk-tolerance criteria for maximum probable loss and business interruption exposure.

## Rationale

Code compliance establishes the legal minimum for fire protection. Insurer requirements frequently exceed code minimums and directly affect property insurance premiums, coverage availability, and claim recovery. Aligning fire protection with the owner's risk criteria ensures the design addresses both regulatory obligations and business continuity objectives for a facility supporting mission-critical GPU workloads.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Code compliance basis | NFPA 75, NFPA 76, NFPA 2001, IBC (current adopted editions) |
| Insurer loss-prevention standard | Comply with insurer-specified standards (e.g., FM Global Data Sheets or equivalent) |
| Maximum probable loss alignment | Fire protection design **SHOULD** limit estimated maximum probable loss to the owner's stated threshold |
| Business interruption mitigation | Fire zoning **SHOULD** limit maximum single-event outage duration per owner risk criteria |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Design documentation demonstrates compliance with NFPA 75, NFPA 76, NFPA 2001, and IBC; insurer loss-prevention requirements are identified and addressed; and owner risk criteria for maximum probable loss and business interruption are documented and incorporated into the design.
2. **Partial Compliance:** Code compliance is demonstrated but insurer requirements or owner risk criteria are not fully addressed.
3. **Non-Compliance:** Design does not demonstrate compliance with applicable fire and building codes.

## Dependencies

- REQ-TRN-FIRE-001

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- NFPA 2001: Standard on Clean Agent Fire Extinguishing Systems
- International Building Code (IBC)
- FM Global Property Loss Prevention Data Sheets (Series 5-32, 5-33)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
