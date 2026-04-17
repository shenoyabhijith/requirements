# Requirement: REQ-TRN-HA-005

## Title

Failure Blast-Radius Isolation

## Requirement Statement

The architecture **SHOULD** isolate failures to the smallest practical blast radius so that a single device or link failure does not disrupt unrelated training jobs, with concurrent jobs outside the failure domain experiencing zero performance degradation.

## Rationale

In a large-scale GPU cluster, multiple independent training jobs run concurrently across different subsets of nodes. If a failure in one part of the fabric propagates — through PFC pause storms, routing reconvergence delays, or shared control-plane instability — it can disrupt jobs that have no dependency on the failed component. Failure isolation through rail boundaries, pod boundaries, or fabric plane separation ensures that the blast radius of any failure is contained to the smallest possible set of affected workloads.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation boundaries | Failures contained within the smallest of: rail, pod, or fabric plane |
| Cross-boundary propagation | PFC pause frames, routing instability, or control-plane events from a failure SHALL NOT propagate beyond the defined isolation boundary |
| Concurrent job protection | Training jobs with no nodes in the failure domain SHALL experience zero performance degradation |
| Failure domain documentation | Each failure domain boundary documented with the maximum number of nodes and jobs affected |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor documents failure domain boundaries at rail, pod, and plane levels; demonstrates that a single device or link failure does not propagate beyond the defined boundary; concurrent jobs outside the failure domain experience zero performance degradation.
2. **Partial Compliance:** Failure domains are defined but cross-boundary propagation is observed in some scenarios (e.g., PFC pause propagation across rails), or concurrent job protection is not verified.
3. **Non-Compliance:** Failure domains are not defined, or a single device failure causes measurable degradation to unrelated training jobs.

## Dependencies

- REQ-TRN-HA-001
- REQ-TRN-HA-004

## References

- IEEE 802.1Qbb — Priority-based Flow Control (PFC)
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/rail-optimized-topologies.md`
- `research/topics/high-availability-convergence.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
