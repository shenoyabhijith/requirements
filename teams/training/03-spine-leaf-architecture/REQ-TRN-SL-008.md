# Requirement: REQ-TRN-SL-008

## Title

Spine Switch Fault-Domain Containment

## Requirement Statement

Each spine switch **SHALL** operate within a defined fault domain such that the loss of a single spine switch does not reduce aggregate fabric bandwidth by more than 1/N (where N is the total number of spine switches in the tier) and does not cause packet loss or session resets on unaffected paths.

## Rationale

In a properly designed Clos fabric, spine switches provide equal-cost paths between all leaf pairs. If a single spine failure cascades beyond its proportional share of bandwidth, the resulting congestion can stall collective operations across the entire cluster. Containing the blast radius to exactly 1/N of the fabric bandwidth ensures that remaining paths absorb the traffic with predictable, bounded degradation rather than cascading failure.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum bandwidth loss per spine failure | 1/N of aggregate fabric bandwidth |
| Packet loss on unaffected paths during spine failure | Zero beyond convergence window |
| Convergence time after spine failure | Shall not exceed 1 second |
| Session reset on unaffected paths | None |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that loss of a single spine switch reduces aggregate bandwidth by exactly 1/N, with no packet loss or session resets on unaffected paths after the convergence window (not exceeding 1 second).
2. **Partial Compliance:** Vendor demonstrates proportional bandwidth reduction but convergence time exceeds 1 second (up to 3 seconds), or minor transient packet loss occurs on unaffected paths during convergence.
3. **Non-Compliance:** Loss of a single spine switch causes cascading failures, persistent packet loss on unaffected paths, or bandwidth reduction greater than 1/N.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-007

## References

- RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
