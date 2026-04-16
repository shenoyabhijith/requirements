# Requirement: REQ-TRN-SL-032

## Title

Failure Isolation to Smallest Practical Blast Radius

## Requirement Statement

The physical architecture **SHALL** isolate failures to the smallest practical blast radius, with no single failure affecting more than one pod.

## Rationale

At 20,000+ GPU scale, a failure that cascades across multiple pods can disrupt thousands of GPUs simultaneously, destroying in-progress training checkpoints and wasting hours of compute time. Containing failures to a single pod limits the blast radius and allows the remaining pods to continue operating. This directly protects GPU utilization and reduces the operational cost of failure recovery.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum failure blast radius | One pod |
| Failure types covered | Single switch failure, single link failure, single power feed failure, single control-plane failure |
| Pod independence | Each pod shall operate with independent control-plane instances |
| Cross-pod failure propagation | Shall not occur for any single failure event |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates that any single failure (switch, link, power feed, or control-plane) affects at most one pod, with no propagation to adjacent pods, validated through failure injection testing.
2. **Partial Compliance:** Vendor contains most single failures to one pod but identifies specific failure scenarios (documented and mitigated) that may briefly affect adjacent pods for less than 10 seconds.
3. **Non-Compliance:** A single failure can propagate to multiple pods, or the vendor cannot demonstrate pod-level failure isolation.

## Dependencies

- REQ-TRN-SL-030

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
