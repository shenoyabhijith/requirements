# Requirement: REQ-TRN-SL-023

## Title

Predictable Latency Across Training Leaf Blocks

## Requirement Statement

Training leaf blocks **SHALL** be deployed in a manner that preserves predictable latency and bandwidth characteristics across the entire training pod, with inter-leaf latency variation not exceeding 1 microsecond.

## Rationale

Collective operations in distributed training require tightly synchronized communication across all participating GPU compute nodes. Inconsistent latency between leaf blocks causes stragglers that delay the entire collective step, reducing GPU utilization. Limiting inter-leaf latency variation to 1 microsecond ensures that no leaf-to-leaf path introduces disproportionate delay during gradient synchronization.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum inter-leaf latency variation | 1 microsecond |
| Hop-count symmetry | All leaf-to-leaf paths within a pod shall traverse the same number of hops |
| Bandwidth uniformity | All leaf-to-spine uplink groups shall provide equal aggregate bandwidth |
| Measurement condition | Under steady-state collective traffic at 80% or greater fabric utilization |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that latency variation between any two leaf switches within a training pod does not exceed 1 microsecond under 80% or greater fabric utilization, with symmetric hop counts across all leaf-to-leaf paths.
2. **Partial Compliance:** Vendor achieves inter-leaf latency variation of 2 microseconds or less, or demonstrates symmetric hop counts but with minor bandwidth asymmetries that are documented and bounded.
3. **Non-Compliance:** Inter-leaf latency variation exceeds 2 microseconds, or hop-count asymmetry exists between leaf-to-leaf paths within the same pod.

## Dependencies

- REQ-TRN-SL-021

## References

- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
