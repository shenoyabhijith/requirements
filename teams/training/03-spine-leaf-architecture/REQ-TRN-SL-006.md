# Requirement: REQ-TRN-SL-006

## Title

Elimination of Single Points of Failure at Pod, Hall, and Service-Domain Scale

## Requirement Statement

The architecture **SHALL** eliminate single points of failure that could isolate an entire compute pod, hall, or service domain beyond the approved fault boundary, ensuring that no single switch, link, power feed, or control-plane element can remove more than one pod from service.

## Rationale

At 20,000-GPU scale, a single point of failure that isolates an entire pod or hall can take thousands of GPUs offline simultaneously, wasting millions of GPU-seconds of compute capacity. Training jobs that lose a significant fraction of their GPU allocation must restart from the last checkpoint, incurring hours of lost progress. Fault-domain containment protects job completion time and overall cluster availability.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum blast radius per single failure | One pod or less |
| Spine switch independence | Each spine switch operates in an independent fault domain |
| Power feed redundancy | Minimum 2 independent power feeds per spine and leaf switch |
| Control-plane isolation | No shared control-plane element spans multiple pods without redundancy |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates that no single component failure (switch, link, power feed, or control-plane element) isolates more than one pod, with failure-mode analysis documentation for all identified single points of failure.
2. **Partial Compliance:** Vendor eliminates single points of failure for most components but identifies one or two residual risks with documented mitigation plans and accepted risk statements.
3. **Non-Compliance:** Vendor design contains unmitigated single points of failure that could isolate an entire hall or multiple pods simultaneously.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-008

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
