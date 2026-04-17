# Requirement: REQ-TRN-SL-011

## Title

Documented and Approved Leaf-to-Spine Oversubscription Ratios

## Requirement Statement

Leaf-to-spine oversubscription ratios **SHALL** be explicitly documented, reviewed, and approved by engineering for each tier of the fabric, with the documented ratios covering the initial 20,000-GPU deployment and each planned expansion phase up to 30,000 GPUs.

## Rationale

Oversubscription ratios directly determine the bandwidth available for collective operations and east-west traffic. Undocumented or unapproved oversubscription can lead to unexpected congestion during peak training workloads, degrading GPU utilization and extending job completion time. Explicit documentation ensures that engineering leadership accepts the performance tradeoffs at each deployment phase and that capacity planning is traceable.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Documentation scope | Each fabric tier (GPU-to-leaf, leaf-to-spine, spine-to-super-spine if applicable) |
| Phase coverage | Initial deployment (20,000 GPUs) through full buildout (30,000 GPUs) |
| Approval authority | Engineering review and sign-off required before deployment |
| Update frequency | Reviewed and re-approved at each expansion phase |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a detailed oversubscription analysis for every fabric tier at each deployment phase, with documented engineering approval signatures and capacity projections.
2. **Partial Compliance:** Vendor documents oversubscription ratios for the initial deployment but does not provide phase-by-phase analysis for expansion, or documentation lacks formal approval.
3. **Non-Compliance:** Vendor does not document oversubscription ratios, or ratios are inconsistent with the proposed topology.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-002
- REQ-TRN-SL-012

## References

- RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
