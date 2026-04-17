# Requirement: REQ-TRN-CG-014

## Title

Elimination of Persistent Oversubscription Points

## Requirement Statement

The network **SHALL** avoid persistent oversubscription points that materially impair collective communication performance, with no fabric tier sustaining greater than 90% average utilization during steady-state training.

## Rationale

A persistent oversubscription point — such as a spine uplink that is consistently saturated — creates a standing bottleneck that degrades every collective operation whose traffic traverses it. Unlike transient congestion that ECN and DCQCN can manage, persistent oversubscription cannot be resolved by rate reduction because the demand structurally exceeds supply. Identifying and eliminating these points ensures that congestion management mechanisms can operate within their designed envelope rather than being overwhelmed by an architectural limitation.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum sustained tier utilization | No fabric tier SHALL sustain greater than 90% average utilization during steady-state training |
| Identification method | Per-tier utilization monitored and reported; tiers exceeding 80% average flagged for review |
| Oversubscription documentation | Oversubscription ratio documented and justified for each fabric tier |
| Remediation | Any identified persistent oversubscription point SHALL be resolved through additional capacity or traffic engineering |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No fabric tier sustains greater than 90% average utilization during steady-state training; per-tier utilization is monitored; oversubscription ratios are documented per tier; persistent oversubscription points are identified and remediated.
2. **Partial Compliance:** Oversubscription ratios are documented but one or more tiers exceed 90% sustained utilization, or monitoring is not per-tier.
3. **Non-Compliance:** Oversubscription ratios are not documented, or persistent oversubscription points exist without remediation or acknowledgment.

## Dependencies

- REQ-TRN-CG-003

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
