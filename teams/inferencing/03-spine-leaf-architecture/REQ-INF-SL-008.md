# Requirement: REQ-INF-SL-008

## Title

Minimal Disruption During Maintenance and Expansion of Inference Leaf Blocks

## Requirement Statement

Inference leaf blocks **SHALL** be arranged so that maintenance and expansion can be performed with minimal disruption to live services, with no more than 5% throughput reduction during planned maintenance on any single leaf block.

## Rationale

Inference services run continuously and must maintain high availability during planned maintenance windows such as software upgrades, hardware replacements, and capacity additions. Limiting throughput reduction to 5% during maintenance ensures that inference request queues do not grow unacceptably and that service-level agreements remain achievable. This requires redundant uplink paths and graceful traffic drainage procedures built into the leaf block design.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum throughput reduction during maintenance | 5% of aggregate inference throughput |
| Maintenance scope | Single leaf block (leaf switch plus connected GPU compute nodes) |
| Traffic drainage time | Shall not exceed 30 seconds for graceful workload migration |
| Redundant uplink paths | Minimum 2 independent uplink paths per leaf switch to spine tier |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates that planned maintenance on a single leaf block results in no more than 5% aggregate throughput reduction, with documented graceful drainage completing within 30 seconds.
2. **Partial Compliance:** Throughput reduction during maintenance is between 5% and 10%, or traffic drainage exceeds 30 seconds but completes within 60 seconds.
3. **Non-Compliance:** Maintenance on a single leaf block causes more than 10% aggregate throughput reduction, or requires complete service interruption.

## Dependencies

- REQ-INF-SL-003
- REQ-INF-SL-004

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
