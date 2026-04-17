# Requirement: REQ-TRN-SL-002

## Title

Scalability from 20,000 to 30,000 GPUs Without Fabric Redesign

## Requirement Statement

The spine-leaf architecture **SHALL** support an initial deployment of 20,000 GPUs and **SHALL** provide a defined expansion path to 30,000 GPUs without requiring a full redesign of the core fabric, including preservation of the existing spine tier, addressing scheme, and routing policy.

## Rationale

GPU cluster deployments grow in phases as demand increases. Requiring a full fabric redesign to scale beyond the initial deployment wastes capital, extends project timelines, and introduces risk to production workloads. A scalable spine-leaf design protects the initial investment and ensures that additional GPU capacity can be brought online without disrupting active training jobs or inferencing services.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU capacity | 20,000 GPUs |
| Target expansion capacity | 30,000 GPUs (50% growth) |
| Spine tier redesign required | No — existing spine switches, links, and addressing preserved |
| Expansion method | Addition of leaf switches, pods, and spine uplinks within the existing Clos framework |
| Maximum port utilization at initial build | 70% of spine radix to reserve headroom for expansion |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor documents a spine-leaf design that supports 20,000 GPUs at initial deployment and scales to 30,000 GPUs by adding leaf switches and uplinks, with no changes to existing spine switches, IP addressing, or routing policy.
2. **Partial Compliance:** Vendor demonstrates scalability to 30,000 GPUs but requires minor spine-tier modifications such as additional spine switches or optic upgrades, with documented justification.
3. **Non-Compliance:** Vendor design requires a complete fabric redesign, spine replacement, or re-addressing to reach 30,000 GPUs.

## Dependencies

- REQ-TRN-SL-001

## References

- RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
