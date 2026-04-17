# Requirement: REQ-TRN-RDMA-006

## Title

Rail Isolation Verification Under Normal and Failure Conditions

## Requirement Statement

Rail isolation, where implemented, **SHALL** be verified under both normal operating conditions and single-failure conditions to confirm that RDMA traffic within a rail does not leak to or from adjacent rails.

## Rationale

Rail-optimized topologies partition GPU compute nodes into isolated groups (rails) to keep collective operation traffic local and predictable. If rail isolation breaks — due to a misconfigured route, a failover path that crosses rail boundaries, or a control-plane error — RDMA traffic from one rail can congest links in another rail, causing unpredictable performance degradation for workloads that depend on isolation guarantees. Verifying isolation under both normal and failure conditions ensures that the rail architecture delivers its intended performance and fault-containment benefits even when the fabric is partially degraded.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Normal-condition verification | Zero cross-rail RDMA traffic observed on inter-rail links during intra-rail collective operations |
| Failure scenarios | Single link failure within a rail and single spine switch failure |
| Failure-condition verification | Cross-rail traffic leakage SHALL NOT occur during single-failure recovery; if the design permits controlled cross-rail failover, the scope and duration SHALL be documented and bounded |
| Measurement method | Per-port traffic counters on all inter-rail links monitored before, during, and after failure injection |
| Performance impact | Intra-rail collective throughput SHALL NOT degrade more than 10% during a single-failure event |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates zero cross-rail RDMA traffic under normal conditions; during single link and single spine switch failures, either zero cross-rail leakage occurs or controlled cross-rail failover is documented and bounded; intra-rail collective throughput degrades by no more than 10% during failure; per-port counters on inter-rail links are recorded throughout testing.
2. **Partial Compliance:** Vendor verifies rail isolation under normal conditions but does not test under failure conditions, or uncontrolled cross-rail traffic is observed during failures, or throughput degradation exceeds 10%.
3. **Non-Compliance:** Vendor does not verify rail isolation, or cross-rail RDMA traffic leakage occurs under normal operating conditions.

## Dependencies

- REQ-TRN-RDMA-001

## References

- `research/topics/rail-optimized-topologies.md`
- `research/topics/gpu-collective-operations.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
