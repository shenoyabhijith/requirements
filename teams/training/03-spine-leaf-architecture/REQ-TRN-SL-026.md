# Requirement: REQ-TRN-SL-026

## Title

Physical Design for Dense GPU Interconnectivity at Full Buildout

## Requirement Statement

The training fabric **SHALL** be engineered so that cable routing, optic density, and switch placement support dense GPU interconnectivity at full 30,000 GPU buildout.

## Rationale

A 30,000 GPU training fabric requires thousands of high-speed optical connections between leaf and spine tiers. If the physical design does not account for cable pathway capacity, optic density per switch, and rack-level switch placement from the outset, the fabric cannot reach full buildout without costly physical rework. Planning for maximum density from day one protects the investment and ensures timely expansion.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Target GPU scale | 30,000 GPUs at full buildout |
| Optic type support | 400 Gbps and 800 Gbps transceivers |
| Cable pathway fill ratio | Shall not exceed 60% at initial 20,000 GPU deployment to allow growth |
| Switch placement | Shall accommodate maximum radix switch form factors in designated spine and leaf positions |
| Fiber management | Structured fiber management with labeled patch panels at each tier |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a physical design that demonstrates cable pathway capacity, optic density, and switch placement sufficient for 30,000 GPUs, with cable pathway fill ratio at or below 60% at 20,000 GPU deployment.
2. **Partial Compliance:** Vendor supports 30,000 GPU buildout but requires minor cable pathway modifications or additional patch panel installation to achieve full density.
3. **Non-Compliance:** Physical design cannot accommodate 30,000 GPU interconnectivity without major rework of cable pathways, switch rack placement, or optic infrastructure.

## Dependencies

- REQ-TRN-SL-024

## References

- IEEE 802.3df-2024 (800GbE PHY)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
