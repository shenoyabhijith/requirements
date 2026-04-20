# Requirement: REQ-INF-SL-003

## Title

Fault Domain Segmentation for Inference Capacity Protection

## Requirement Statement

Inference network construction **SHALL** segment fault domains so that localized failures do not disrupt large portions of user-facing services, with no single fault domain containing more than 10% of inference capacity.

## Rationale

Inference workloads serve real-time user requests, and a large-scope outage directly impacts service availability and user experience. By limiting each fault domain to no more than 10% of total inference capacity, the blast radius of any single failure event—such as a spine switch failure, power distribution loss, or cooling system fault—is bounded. This segmentation ensures that remaining capacity can absorb redistributed inference traffic without violating service-level agreements.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum capacity per fault domain | 10% of total inference GPU capacity |
| Minimum number of fault domains | 10 |
| Fault domain boundary | Defined by independent spine paths, power feeds, and cooling zones |
| Failure containment scope | Single spine, single power feed, or single cooling zone |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a fabric design with at least 10 independent fault domains, each containing no more than 10% of total inference capacity, with documented failure-containment boundaries.
2. **Partial Compliance:** Vendor design limits fault domains to 10–15% of inference capacity, or achieves fewer than 10 but more than 5 independent fault domains.
3. **Non-Compliance:** Any single fault domain contains more than 15% of inference capacity, or fault domain boundaries are not clearly documented.

## Dependencies

- REQ-TRN-SL-002

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
