# Requirement: REQ-TRN-CAB-013

## Title

Proper Bend Radius, Tension Limits, Separation, and Support Intervals

## Requirement Statement

All installed cabling **SHALL** maintain minimum bend radius, maximum tensile load, cable separation, and support interval specifications as defined by the cable manufacturer and applicable TIA standards, with bend radius not less than 10 times the cable outer diameter for fiber optic cables under no-load conditions and support intervals not exceeding 1.5 m for horizontal fiber runs.

## Rationale

Violating bend radius or tension limits causes micro-bending losses in fiber and signal degradation in copper, leading to intermittent link errors that are difficult to diagnose. In a facility supporting 20,000 GPUs, even a small percentage of marginal links can cause widespread training job interruptions. Enforcing proper installation practices from the outset prevents latent physical-layer failures that surface under thermal cycling or facility vibration.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum fiber bend radius (no load) | 10 times cable outer diameter |
| Minimum fiber bend radius (under load) | 15 times cable outer diameter |
| Maximum pulling tension (fiber) | Per manufacturer specification, not to exceed 2,700 N for outdoor cables |
| Support interval (horizontal fiber) | Not exceeding 1.5 m |
| Support interval (vertical fiber) | Not exceeding 1.0 m |
| Separation from EMI sources | Per TIA-569 minimums |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor documents compliance with all bend radius, tension, support interval, and separation specifications and provides installation quality assurance procedures including post-installation testing to verify compliance.
2. **Partial Compliance:** Vendor meets bend radius and tension limits but support intervals exceed specified maximums in some areas, or separation from EMI sources is not documented.
3. **Non-Compliance:** Vendor does not document or enforce bend radius, tension, or support interval requirements, or installed cabling shows visible bend radius violations.

## Dependencies

- REQ-TRN-CAB-007
- REQ-TRN-CAB-014

## References

- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces
- IEC 60794 Series (optical fiber cable specifications)
- IEC 61300 Series (fiber optic interconnecting devices)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
