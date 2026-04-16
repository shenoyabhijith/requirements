# Requirement: REQ-TRN-MON-024

## Title

Granular Telemetry Isolation by Infrastructure Segment

## Requirement Statement

Telemetry collection for training halls **SHALL** be granular enough to isolate and report on conditions at the pod, row, rack, and fabric-segment levels independently, with each level queryable as a distinct scope within the monitoring platform.

## Rationale

Training clusters are organized into hierarchical physical and logical segments. When performance degrades, operators must quickly determine whether the issue is localized to a single rack, an entire row, a pod, or a fabric segment. Granular scoping enables targeted troubleshooting, reduces mean time to repair, and avoids unnecessary disruption to unaffected training jobs.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation levels | Pod, row, rack, and fabric-segment |
| Query granularity | Each level independently selectable in dashboards and API queries |
| Topology awareness | Telemetry platform maintains a logical model mapping devices to physical location hierarchy |
| Label consistency | All telemetry data tagged with pod, row, rack, and fabric-segment identifiers |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates telemetry data tagged and queryable at pod, row, rack, and fabric-segment levels with a topology-aware model that supports independent scoping at each level.
2. **Partial Compliance:** Vendor supports some isolation levels but cannot independently query at all four levels, or tagging is incomplete across some infrastructure components.
3. **Non-Compliance:** Vendor provides only flat, site-wide aggregation with no ability to isolate telemetry by physical or logical segment.

## Dependencies

- REQ-TRN-MON-021

## References

- OpenConfig gNMI Specification
- `research/topics/streaming-telemetry.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
