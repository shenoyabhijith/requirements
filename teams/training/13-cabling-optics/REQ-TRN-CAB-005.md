# Requirement: REQ-TRN-CAB-005

## Title

Dedicated Cable Pathways and Patching Sized for 30,000-GPU Buildout

## Requirement Statement

The facility **SHALL** provide dedicated cable trays, conduits, and patch room infrastructure sized to accommodate the full 30,000-GPU buildout from initial construction, with pathway fill ratios not exceeding 50% at the 20,000-GPU deployment stage.

## Rationale

Undersized cable pathways become bottlenecks during expansion, forcing costly pathway additions that may require ceiling or floor modifications in active data halls. Sizing pathways for the full 30,000-GPU target from the start ensures that expansion cabling can be pulled without disrupting existing production circuits or exceeding safe pathway loading limits that could damage installed cables.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Pathway sizing target | 30,000-GPU full buildout |
| Maximum pathway fill at 20,000-GPU stage | 50% of rated pathway capacity |
| Maximum pathway fill at 30,000-GPU stage | 80% of rated pathway capacity |
| Patch room rack positions | Pre-allocated for 30,000-GPU patching requirements |
| Minimum tray width for backbone runs | 600 mm for fiber-only trays |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor's pathway design is documented for the 30,000-GPU buildout, pathway fill does not exceed 50% at the 20,000-GPU stage and 80% at full buildout, and patch room space is pre-allocated for the full target.
2. **Partial Compliance:** Pathways are sized for 30,000 GPUs but fill ratios exceed 50% at the 20,000-GPU stage, or patch room space requires minor additions for full buildout.
3. **Non-Compliance:** Pathways are sized only for the initial 20,000-GPU deployment, or fill ratios exceed 80% at the initial stage.

## Dependencies

- REQ-TRN-CAB-001
- REQ-TRN-CAB-006

## References

- TIA-569 Telecommunications Pathways and Spaces
- TIA-568 Structured Cabling Standard
- NFPA 70 National Electrical Code (pathway fill requirements)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
