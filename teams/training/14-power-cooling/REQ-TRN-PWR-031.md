# Requirement: REQ-TRN-PWR-031

## Title

Cooling Fault Domains Aligned with Pod, Row, and Hall Boundaries

## Requirement Statement

The cooling infrastructure **SHALL** be segmented into independent fault domains that align with pod, row, and hall boundaries, such that a cooling system failure in any single fault domain **SHALL NOT** cause thermal exceedances in equipment served by any other fault domain, and each fault domain **SHALL** be independently controllable and monitorable.

## Rationale

Training jobs often span an entire pod or hall. If cooling fault domains do not align with these operational boundaries, a cooling failure in one area can cascade thermally into an adjacent pod running a separate training job, causing unnecessary job interruption. Aligning cooling fault domains with pod and hall boundaries ensures that cooling failures are contained to the affected operational unit, limiting blast radius and enabling targeted recovery.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fault domain alignment | Cooling fault domains **SHALL** align with pod, row, and hall boundaries |
| Fault isolation | Single fault domain failure **SHALL NOT** cause thermal exceedances in adjacent domains |
| Independent control | Each fault domain **SHALL** have independent temperature setpoint and capacity control |
| Independent monitoring | Each fault domain **SHALL** have dedicated temperature and flow monitoring |
| Cross-domain thermal impact | Inlet temperature rise in adjacent domains **SHALL NOT** exceed 2°C during a single-domain cooling failure |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates cooling fault domains aligned with pod/row/hall boundaries, with independent control and monitoring per domain, and adjacent domain inlet temperature rise under 2°C during single-domain failure testing.
2. **Partial Compliance:** Vendor provides fault domain segmentation but domains do not align with operational boundaries, or cross-domain thermal impact exceeds 2°C.
3. **Non-Compliance:** Vendor cooling infrastructure operates as a single shared system without fault domain segmentation, or a single cooling failure causes thermal exceedances across multiple operational boundaries.

## Dependencies

- REQ-TRN-PWR-026
- REQ-TRN-PWR-028

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
