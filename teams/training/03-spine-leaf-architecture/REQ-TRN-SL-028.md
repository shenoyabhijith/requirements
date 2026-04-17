# Requirement: REQ-TRN-SL-028

## Title

Non-Blocking Leaf-to-Spine Tier for Performance-Sensitive Training

## Requirement Statement

The training fabric **SHOULD** support non-blocking operation for the most performance-sensitive training environments with 1:1 oversubscription at the leaf-to-spine tier.

## Rationale

Large-scale training jobs that perform all-reduce across thousands of GPUs are highly sensitive to any bandwidth reduction between tiers. Non-blocking 1:1 oversubscription at the leaf-to-spine tier ensures that aggregate uplink bandwidth from each leaf switch matches or exceeds aggregate downlink bandwidth from attached GPU compute nodes. This eliminates the leaf-to-spine tier as a throughput constraint during collective operations.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Oversubscription ratio at leaf-to-spine tier | 1:1 (non-blocking) |
| Aggregate uplink bandwidth per leaf | Equal to or greater than aggregate GPU-facing port bandwidth |
| Applicability | Performance-sensitive training environments (large collective operations) |
| Verification condition | Under sustained all-reduce traffic at 80% or greater of GPU NIC line rate |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a leaf-to-spine design with 1:1 oversubscription for performance-sensitive training pods, demonstrated under sustained all-reduce traffic at 80% or greater GPU NIC line rate.
2. **Partial Compliance:** Vendor achieves leaf-to-spine oversubscription of 1.5:1 or better, with documented justification for the oversubscription and congestion mitigation mechanisms.
3. **Non-Compliance:** Leaf-to-spine oversubscription exceeds 2:1 for performance-sensitive training pods, or vendor cannot demonstrate sustained collective throughput at 80% or greater GPU NIC line rate.

## Dependencies

- REQ-TRN-SL-021
- REQ-TRN-SL-027

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
