# Requirement: REQ-TRN-SL-019

## Title

Alignment with Facility Power, Cooling, and Fault-Domain Strategy

## Requirement Statement

The spine-leaf architecture **SHALL** align with the facility's power distribution, cooling zone, and fault-domain strategy, ensuring that network fault domains do not span multiple electrical or cooling fault domains and that network pod boundaries correspond to facility infrastructure boundaries.

## Rationale

Misalignment between network fault domains and facility infrastructure boundaries creates hidden dependencies where a power or cooling failure in one zone can cascade into network failures in an adjacent zone. When network pods span multiple electrical feeds or cooling zones, a single infrastructure event can affect more GPU compute nodes than the fault-domain analysis predicts, increasing the blast radius beyond acceptable limits and complicating incident response.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Network fault domain alignment | One-to-one correspondence with electrical and cooling fault domains |
| Pod boundary alignment | Network pod boundaries coincide with facility infrastructure zone boundaries |
| Cross-domain dependencies | None permitted without documented risk acceptance |
| Power redundancy per network pod | Minimum 2N power feeds from independent electrical buses |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a fault-domain map showing one-to-one alignment between network pods and facility infrastructure zones (power and cooling), with no cross-domain dependencies, and minimum 2N power redundancy per network pod.
2. **Partial Compliance:** Vendor demonstrates alignment for most pods but identifies minor boundary mismatches with documented risk acceptance and mitigation measures.
3. **Non-Compliance:** Network fault domains span multiple electrical or cooling zones without mitigation, or vendor does not provide a fault-domain alignment analysis.

## Dependencies

- REQ-TRN-SL-006
- REQ-TRN-SL-015

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- ASHRAE TC 9.9 (Thermal Guidelines for Data Processing Environments)
- `research/topics/power-cooling-network-switches.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
