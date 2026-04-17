# Requirement: REQ-INF-SL-006

## Title

Support for East-West and North-South Traffic Patterns

## Requirement Statement

The inference fabric **SHALL** support both east-west service communication and north-south client-serving traffic patterns without requiring separate physical fabrics.

## Rationale

Inference deployments generate two distinct traffic patterns: east-west traffic between GPU compute nodes performing distributed model serving, and north-south traffic between inference endpoints and external clients or upstream application tiers. The spine-leaf architecture must accommodate both patterns efficiently to avoid over-provisioning separate networks and to simplify operations. Failure to support both patterns within a unified fabric increases cost, cabling complexity, and operational burden.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| East-west bandwidth allocation | Minimum 60% of leaf-to-spine bisection bandwidth available for east-west traffic |
| North-south bandwidth allocation | Minimum 25% of leaf-to-spine bisection bandwidth available for north-south traffic |
| Traffic pattern coexistence | Both patterns supported on the same physical fabric with QoS differentiation |
| Leaf uplink utilization threshold | Shall not exceed 80% sustained utilization on any single uplink |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a single fabric design supporting concurrent east-west and north-south traffic patterns with documented bandwidth allocations meeting or exceeding specified minimums, and QoS policies differentiating traffic classes.
2. **Partial Compliance:** Vendor supports both traffic patterns but cannot guarantee bandwidth minimums for one pattern under peak load of the other.
3. **Non-Compliance:** Vendor requires separate physical fabrics for east-west and north-south traffic, or cannot demonstrate concurrent support.

## Dependencies

- REQ-INF-SL-001
- REQ-INF-SF-001

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
