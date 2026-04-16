# Requirement: REQ-TRN-SL-034

## Title

Spare Capacity for Future Training Cluster Growth

## Requirement Statement

Training fabrics **SHALL** include sufficient spare rack space, pathway capacity, and patching capacity to support future cluster growth, with a minimum of 25% spare capacity.

## Rationale

AI training infrastructure grows rapidly as model sizes increase and new workloads are onboarded. Insufficient spare capacity in rack space, cable pathways, and patching infrastructure forces costly and disruptive physical retrofits. Reserving a minimum of 25% spare capacity across these physical resources ensures that the next expansion phase can proceed without construction delays or impact to existing operations.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare rack space | 25% of initial deployment rack count |
| Minimum spare pathway capacity | 25% of initial pathway fill |
| Minimum spare patching capacity | 25% of initial patch panel port count |
| Spare power and cooling | Shall align with spare rack space allocation |
| Documentation | Spare capacity inventory shall be maintained and updated at each expansion milestone |

## Compliance Criteria

1. **Full Compliance:** Vendor design includes at least 25% spare rack space, pathway capacity, and patching capacity beyond the initial deployment, with spare capacity documented and allocated for future growth.
2. **Partial Compliance:** Vendor provides 15% to 24% spare capacity across physical resources, or meets 25% in some categories but not all.
3. **Non-Compliance:** Spare capacity is below 15% in any physical resource category, or no spare capacity plan exists.

## Dependencies

- REQ-TRN-SL-026
- REQ-TRN-SL-031

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
