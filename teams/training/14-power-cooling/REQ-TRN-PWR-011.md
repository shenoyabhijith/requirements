# Requirement: REQ-TRN-PWR-011

## Title

Electrical, Mechanical, and CDU Spaces Sized for Full Buildout

## Requirement Statement

Electrical rooms, mechanical rooms, and coolant distribution unit (CDU) spaces **SHALL** be sized, structurally rated, and provisioned with pathways (conduit, cable tray, piping penetrations) sufficient to accommodate all equipment required at the full 30,000-GPU buildout capacity, even if only initial-phase equipment is installed at commissioning.

## Rationale

Room dimensions, structural floor loading, and pathway penetrations are among the most expensive and disruptive elements to modify after construction. Undersized rooms or insufficient penetrations force costly structural modifications during expansion phases, delay capacity additions, and risk production disruption. Pre-sizing these spaces for full buildout is a low-marginal-cost decision during initial construction that preserves expansion flexibility.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Electrical room sizing | Floor area and structural capacity for full 30,000-GPU electrical load equipment |
| Mechanical room sizing | Floor area and structural capacity for full 30,000-GPU cooling plant equipment |
| CDU space sizing | Floor area for N+1 CDUs per cooling zone at full buildout |
| Conduit and cable tray | Installed or sleeved for full buildout cabling volume |
| Piping penetrations | Cored and sleeved for full buildout pipe routing |
| Floor loading | Minimum 2,500 kg/m² in electrical and mechanical rooms |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides floor plans and structural calculations demonstrating that electrical rooms, mechanical rooms, and CDU spaces accommodate full 30,000-GPU buildout equipment, with conduit, cable tray, and piping penetrations pre-installed or sleeved, and floor loading rated at minimum 2,500 kg/m².
2. **Partial Compliance:** Vendor sizes rooms for full buildout but pathways or penetrations are not pre-provisioned, or floor loading documentation is incomplete.
3. **Non-Compliance:** Rooms are sized only for initial-phase equipment, or structural capacity is insufficient for full buildout equipment loads.

## Dependencies

- REQ-TRN-PWR-001
- REQ-TRN-PWR-002
- REQ-TRN-PWR-010

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- NFPA 70, National Electrical Code
- ASHRAE TC 9.9, Thermal Guidelines for Data Processing Environments
- Local building codes and structural engineering standards

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
