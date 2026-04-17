# Requirement: REQ-TRN-SL-009

## Title

Cable Pathway and Patching Field Sizing for Full 30,000-GPU Buildout

## Requirement Statement

Cable pathways, tray systems, and patching fields **SHALL** be sized and installed for the full 30,000-GPU buildout from the initial construction phase, with a minimum of 30% additional capacity beyond the 30,000-GPU cable count to accommodate maintenance spares and future technology transitions.

## Rationale

Retrofitting cable pathways and patching fields in a live data center is disruptive, expensive, and risks damage to active fiber links. Pre-sizing the physical infrastructure for the full buildout avoids construction rework in occupied halls, reduces the risk of accidental cable disturbance during expansion, and ensures that future phases can be cabled without pathway congestion that increases bend-radius violations and connector failures.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Pathway sizing target | Full 30,000-GPU buildout |
| Additional capacity margin | Minimum 30% above 30,000-GPU cable count |
| Patching field capacity | Pre-installed panels and frames for full buildout |
| Tray fill ratio at full buildout | Shall not exceed 70% of rated tray capacity |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides pathway, tray, and patching field designs sized for the full 30,000-GPU buildout plus 30% margin, with tray fill ratios not exceeding 70% at full build, documented in construction drawings.
2. **Partial Compliance:** Vendor sizes pathways for the full buildout but provides less than 30% margin, or tray fill exceeds 70% at full build with documented mitigation.
3. **Non-Compliance:** Vendor sizes pathways only for the initial 20,000-GPU deployment, requiring construction rework for expansion.

## Dependencies

- REQ-TRN-SL-002
- REQ-TRN-SL-003

## References

- TIA-568 (Commercial Building Telecommunications Cabling Standard)
- TIA-606 (Administration Standard for Telecommunications Infrastructure)
- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
