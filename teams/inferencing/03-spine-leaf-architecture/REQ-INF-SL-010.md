# Requirement: REQ-INF-SL-010

## Title

Spare Cable Pathway Capacity for Future Inference Expansion

## Requirement Statement

Cable pathways serving inference clusters **SHALL** include capacity for future service nodes, load-balancing tiers, and additional GPU blocks with a minimum of 25% spare pathway capacity relative to the initial deployment.

## Rationale

Physical cable pathway exhaustion is one of the most expensive and disruptive constraints to address retroactively in a datacenter. Reserving at least 25% spare capacity in cable trays, conduits, and structured cabling pathways at initial deployment ensures that future GPU blocks, service nodes, and network tiers can be added without costly pathway reconstruction or rerouting of existing cables.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare pathway capacity | 25% above initial deployment cable fill |
| Pathway types | Cable trays, conduits, overhead ladder racks, and under-floor pathways |
| Growth accommodation | Service nodes, load-balancing tiers, and additional GPU blocks |
| Cable tray fill ratio at deployment | Shall not exceed 60% of rated capacity |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a cabling plan demonstrating at least 25% spare pathway capacity across all pathway types, with cable tray fill not exceeding 60% at initial deployment.
2. **Partial Compliance:** Spare pathway capacity is between 15% and 25%, or cable tray fill is between 60% and 70% at initial deployment.
3. **Non-Compliance:** Spare pathway capacity is less than 15%, or cable trays exceed 70% fill at initial deployment.

## Dependencies

- REQ-INF-SL-002
- REQ-INF-SL-004

## References

- TIA-568 (Commercial Building Telecommunications Cabling Standard)
- `research/topics/800g-optics-cabling.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
