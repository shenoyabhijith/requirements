# Requirement: REQ-INF-PWR-004

## Title

Electrical Fault Confinement to Smallest Practical Service Domain

## Requirement Statement

The electrical distribution architecture **SHALL** confine any single electrical fault (breaker trip, transformer failure, or bus fault) to the smallest practical service domain, such that no single electrical fault impacts more than 5% of the total inferencing GPU compute node population or more than one service zone boundary.

## Rationale

Inferencing services depend on high availability across the GPU fleet. Electrical faults that cascade across large portions of the infrastructure cause disproportionate service degradation visible to end users. Confining fault impact to 5% or less of the GPU population limits the blast radius of any single electrical event, enables rapid service recovery through load redistribution, and aligns electrical fault domains with service-zone boundaries for predictable failure behavior.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum fault impact on GPU population | No more than 5% of total inferencing GPUs affected by any single electrical fault |
| Service zone alignment | Single fault **SHALL NOT** cross more than one service-zone boundary |
| Fault types covered | Breaker trip, transformer failure, bus fault, and feeder failure |
| Fault isolation time | Protective devices **SHALL** isolate faults within 100 milliseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates electrical fault domain design limiting single-fault impact to 5% or less of GPU population, aligned with service-zone boundaries, with fault isolation within 100 ms for all covered fault types.
2. **Partial Compliance:** Vendor limits fault impact but exceeds 5% threshold for some fault types, or fault isolation exceeds 100 ms.
3. **Non-Compliance:** Vendor electrical design allows single faults to impact more than 10% of GPU population, or faults cross multiple service-zone boundaries.

## Dependencies

- REQ-INF-PWR-003
- REQ-INF-PWR-010

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- NFPA 70 — National Electrical Code (selective coordination requirements)
- IEEE 3006.5 — Recommended Practice for the Design of Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
