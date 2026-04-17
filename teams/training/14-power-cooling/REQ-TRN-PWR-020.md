# Requirement: REQ-TRN-PWR-020

## Title

As-Built Documentation: One-Line Diagrams, Cooling Flow Diagrams, Equipment Schedules, and Fault-Domain Maps

## Requirement Statement

The vendor **SHALL** deliver as-built documentation that includes electrical one-line diagrams, cooling flow diagrams, equipment and load schedules, and fault-domain maps, updated to reflect the actual installed configuration within 30 days of commissioning completion for each phase, with all documents delivered in both native-editable and PDF formats.

## Rationale

As-built documentation is essential for safe operation, troubleshooting, and future expansion planning. One-line diagrams enable operators to trace power paths during fault isolation. Cooling flow diagrams ensure that maintenance personnel understand coolant routing. Equipment and load schedules support capacity planning. Fault-domain maps enable operations teams to assess blast radius during incidents. Without accurate as-built records, operational risk increases and expansion planning becomes unreliable.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Electrical one-line diagrams | From utility entrance through rack PDU, showing all breakers, transformers, UPS, ATS, and panel schedules |
| Cooling flow diagrams | From cooling plant through CDU to rack-level delivery, showing all pumps, valves, and flow paths |
| Equipment schedules | Nameplate data, location, fault domain, and rated capacity for all power and cooling equipment |
| Load schedules | Per-rack and per-circuit actual connected load and design load |
| Fault-domain maps | Visual mapping of each rack to its power and cooling fault domain |
| Delivery timeline | Within 30 days of commissioning completion per phase |
| Document formats | Native-editable (e.g., DWG, Visio) and PDF |
| Capacity forecasting | Documentation includes 18-month capacity forecast updated every 30 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor delivers all five document types (one-line diagrams, cooling flow diagrams, equipment schedules, load schedules, fault-domain maps) in both native-editable and PDF formats within 30 days of each phase's commissioning completion, accurately reflecting the installed configuration.
2. **Partial Compliance:** Vendor delivers most document types but one or more are missing, delivery exceeds 30 days, or documents are provided only in PDF without native-editable format.
3. **Non-Compliance:** Vendor does not deliver as-built documentation, or documentation does not reflect the actual installed configuration.

## Dependencies

- REQ-TRN-PWR-006
- REQ-TRN-PWR-018
- REQ-TRN-PWR-019

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- NFPA 70, National Electrical Code
- ASHRAE Guideline 0, The Commissioning Process
- IEEE Std 3007.2, Recommended Practice for the Maintenance of Industrial and Commercial Power Systems

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
