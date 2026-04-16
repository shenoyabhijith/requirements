# Requirement: REQ-TRN-SL-031

## Title

Cabling Plant Capacity for High-Density AI Training Fabrics

## Requirement Statement

The cabling plant serving training clusters **SHALL** account for elevated port density, optic density, and pathway demand associated with large AI training fabrics.

## Rationale

AI training fabrics at 20,000+ GPU scale produce far higher cable counts and optic density than conventional datacenter networks. Undersized cable pathways, tray fills, or patch panel capacity create physical bottlenecks that prevent the fabric from reaching design capacity. The cabling plant must be designed for the specific density demands of training-scale spine-leaf architectures from initial construction.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Cable pathway fill ratio | Shall not exceed 60% at initial deployment to allow growth |
| Patch panel density | Shall support maximum port count per spine and leaf switch at full radix |
| Fiber type | Single-mode or multi-mode as required by optic reach; minimum OM4 for multi-mode |
| Cable management | Structured cable management with bend-radius protection and labeled pathways |
| Optic density per rack | Shall accommodate full population of 400 Gbps or 800 Gbps transceivers per switch |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a cabling plant design that supports full port density at all tiers, maintains 60% or lower pathway fill at initial deployment, and includes structured cable management with bend-radius protection.
2. **Partial Compliance:** Vendor supports full port density but pathway fill exceeds 60% at initial deployment, or structured cable management is partially implemented.
3. **Non-Compliance:** Cabling plant cannot support full port density at any tier, or pathway fill exceeds 80% at initial deployment.

## Dependencies

- REQ-TRN-SL-026

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
