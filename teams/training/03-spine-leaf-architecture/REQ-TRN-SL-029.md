# Requirement: REQ-TRN-SL-029

## Title

Documentation and Approval of Intentional Oversubscription

## Requirement Statement

Any intentional oversubscription within the training fabric **SHALL** be documented, justified, and formally approved by engineering.

## Rationale

Oversubscription in a training fabric directly affects collective operation performance and GPU utilization. Undocumented oversubscription creates hidden bottlenecks that are difficult to diagnose during production incidents. Requiring formal documentation and engineering approval ensures that every oversubscription point is a deliberate design decision with understood performance trade-offs rather than an oversight.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Documentation scope | Every tier where oversubscription ratio exceeds 1:1 |
| Required documentation elements | Tier location, oversubscription ratio, traffic justification, and expected performance impact |
| Approval authority | Engineering lead or designated network architect |
| Review frequency | At each capacity expansion milestone |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a design document identifying every point of intentional oversubscription, the ratio at each tier, the workload justification, and evidence of formal engineering approval for each instance.
2. **Partial Compliance:** Vendor documents oversubscription ratios at each tier but lacks formal engineering approval or workload-specific justification for each instance.
3. **Non-Compliance:** Vendor design contains undocumented oversubscription, or no engineering approval process exists for oversubscription decisions.

## Dependencies

- REQ-TRN-SL-028

## References

- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
