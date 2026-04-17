# Requirement: REQ-TRN-FIRE-018

## Title

Fire Zoning Limits Blast Radius of Event Affecting Training Pod, Row, or Hall

## Requirement Statement

Fire zone boundaries in training areas **SHALL** be designed to limit the maximum blast radius of a single fire event such that no more than one training pod (or 512 GPUs, whichever is smaller) is within the directly affected fire zone, and fire-rated separations between training zones **SHALL** achieve a minimum 2-hour fire-resistance rating per IBC and NFPA 75.

## Rationale

Training jobs may run across thousands of GPUs for days or weeks. A fire event that affects multiple pods simultaneously can terminate multiple long-running jobs, wasting days of compute time and delaying research milestones. Limiting the blast radius to a single pod or 512 GPUs confines the operational impact and enables faster recovery by preserving adjacent training capacity.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum blast radius | 1 training pod or 512 GPUs per fire zone, whichever is smaller |
| Fire-rated separation | Minimum 2-hour fire-resistance rating between training fire zones |
| Shared infrastructure isolation | Cooling, power, and cable pathways crossing fire zone boundaries **SHALL** have fire-rated penetration seals and automatic isolation capability |
| Smoke migration control | Smoke dampers or equivalent at all HVAC duct penetrations through fire zone boundaries |
| Zone pressure management | Fire zones **SHOULD** maintain neutral or slightly negative pressure relative to adjacent zones during suppression discharge |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fire zones limit exposure to no more than 1 pod or 512 GPUs; 2-hour fire-rated separations are provided between zones; shared infrastructure crossings are sealed and isolatable; smoke dampers are installed at all HVAC penetrations; and zone pressure management is addressed.
2. **Partial Compliance:** Fire zones exist but encompass more than 512 GPUs, or shared infrastructure crossings lack automatic isolation.
3. **Non-Compliance:** No fire zoning aligned with training pod boundaries, or no fire-rated separations between training areas.

## Dependencies

- REQ-TRN-FIRE-004
- REQ-TRN-FIRE-012
- REQ-TRN-FIRE-017

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- International Building Code (IBC), Chapter 7

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
