# Requirement: REQ-INF-PWR-010

## Title

Cooling and Electrical Fault Domains Aligned with Service-Zone Boundaries

## Requirement Statement

The cooling and electrical fault domains **SHALL** be aligned with inferencing service-zone boundaries, such that a cooling or electrical fault in any single fault domain **SHALL NOT** cause thermal exceedances or power loss in any adjacent service zone, and each fault domain **SHALL** serve no more than 5% of the total inferencing GPU compute node population.

## Rationale

Inferencing services are organized into service zones for load distribution, failover, and capacity management. When cooling and electrical fault domains cross service-zone boundaries, a single infrastructure fault disrupts multiple service zones simultaneously, exceeding the service's ability to absorb the failure through load redistribution. Aligning fault domains with service zones ensures predictable failure behavior and enables service-level fault tolerance mechanisms to operate as designed.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fault domain alignment | Cooling and electrical fault domains **SHALL** align with service-zone boundaries |
| Maximum fault domain size | No more than 5% of total inferencing GPU compute node population per fault domain |
| Cross-zone fault isolation | Single fault domain failure **SHALL NOT** impact adjacent service zones |
| Cooling cross-zone thermal impact | Inlet temperature rise in adjacent zones **SHALL NOT** exceed 2°C during single-domain cooling failure |
| Electrical cross-zone impact | Zero power interruption to adjacent zones during single-domain electrical fault |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates fault domains aligned with service zones, each serving 5% or less of GPU population, with verified cross-zone isolation for both cooling (under 2°C impact) and electrical (zero interruption) failures.
2. **Partial Compliance:** Vendor provides fault domain segmentation but domains serve more than 5% of GPU population, or cross-zone thermal impact exceeds 2°C.
3. **Non-Compliance:** Vendor cooling or electrical fault domains cross service-zone boundaries, or a single fault domain failure impacts multiple service zones.

## Dependencies

- REQ-INF-PWR-004
- REQ-INF-PWR-008

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
