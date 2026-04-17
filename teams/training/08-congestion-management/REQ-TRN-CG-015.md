# Requirement: REQ-TRN-CG-015

## Title

Non-Blocking Fabric Where Required by Workload Objectives

## Requirement Statement

Training fabrics **SHOULD** be engineered as non-blocking at the backend GPU interconnect tier, with an oversubscription ratio not exceeding 1:1 between leaf downlinks and leaf-to-spine uplinks for RDMA traffic.

## Rationale

Distributed training collective operations require full bisection bandwidth — every GPU must be able to communicate with every other GPU at line rate simultaneously during AllReduce. An oversubscribed backend fabric creates a structural bottleneck that no amount of congestion management can resolve, because the aggregate demand for bandwidth exceeds what the fabric can supply. Non-blocking design at the GPU interconnect tier ensures that the fabric can deliver the bisection bandwidth that collective operations require.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Backend oversubscription ratio | Not exceeding 1:1 (non-blocking) between leaf downlinks and leaf-to-spine uplinks for RDMA traffic |
| Frontend oversubscription | MAY exceed 1:1 for non-RDMA traffic tiers where justified by traffic analysis |
| Verification method | Aggregate leaf downlink bandwidth compared to aggregate leaf uplink bandwidth per device |
| Documentation | Oversubscription ratio documented per tier with workload justification |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Backend GPU interconnect tier is non-blocking (1:1 or better oversubscription); oversubscription ratios are documented per tier with workload justification; any tier exceeding 1:1 has documented analysis showing collective performance is not materially impaired.
2. **Partial Compliance:** Backend oversubscription slightly exceeds 1:1 (up to 1.2:1) with documented justification and performance validation.
3. **Non-Compliance:** Backend GPU interconnect fabric is oversubscribed beyond 1.2:1 without justification, or oversubscription ratios are not documented.

## Dependencies

- REQ-TRN-CG-014

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
