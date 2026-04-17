# Requirement: REQ-INF-FIRE-002

## Title

Inference Zones Arranged to Confine Fire Incidents to Smallest Practical Area

## Requirement Statement

Fire zones in inferencing areas **SHALL** be sized and arranged so that a fire event is confined to the smallest practical area, with no single fire zone encompassing more than one inference service block or 256 GPUs (whichever is smaller), and fire-rated separations between inference zones **SHALL** achieve a minimum 2-hour fire-resistance rating.

## Rationale

Inferencing workloads are distributed across service blocks that can operate independently. Confining fire zones to individual service blocks ensures that a fire event affects the smallest number of inference endpoints, enabling traffic to be redirected to surviving blocks with minimal latency impact. Smaller fire zones reduce the maximum probable loss per event and accelerate recovery.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum fire zone size | 1 inference service block or 256 GPUs, whichever is smaller |
| Fire-rated separation | Minimum 2-hour fire-resistance rating between inference fire zones |
| Shared infrastructure isolation | Cooling, power, and cable pathways crossing fire zone boundaries sealed and isolatable |
| Smoke control | Smoke dampers at all HVAC penetrations through inference fire zone boundaries |
| Zone independence | Each inference fire zone independently serviceable for detection, alarm, and suppression |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fire zones do not exceed 1 service block or 256 GPUs; 2-hour fire-rated separations are provided; shared infrastructure crossings are sealed and isolatable; smoke dampers are installed; and each zone operates independently.
2. **Partial Compliance:** Fire zones exist but exceed 256 GPUs, or shared infrastructure crossings lack isolation capability.
3. **Non-Compliance:** No fire zoning aligned with inference service blocks, or no fire-rated separations between inference areas.

## Dependencies

- REQ-TRN-FIRE-004
- REQ-INF-FIRE-001

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- International Building Code (IBC), Chapter 7

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
