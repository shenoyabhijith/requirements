# Requirement: REQ-TRN-SL-012

## Title

Near Non-Blocking Fabric Performance with Maximum 1.2:1 Leaf-to-Spine Oversubscription

## Requirement Statement

The fabric design **SHOULD** target non-blocking or near non-blocking performance for the most demanding GPU workloads, with oversubscription not exceeding 1.2:1 at the leaf-to-spine tier under the initial 20,000-GPU deployment and all subsequent expansion phases.

## Rationale

Distributed training collective operations generate bursty, all-to-all traffic that is highly sensitive to bandwidth contention at the leaf-to-spine tier. Oversubscription ratios above 1.2:1 measurably increase tail latency during all-reduce operations, extending gradient synchronization time and reducing GPU utilization. A 1.2:1 ceiling provides a small cost-optimization margin while keeping performance degradation within acceptable bounds for large-scale training jobs.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum leaf-to-spine oversubscription | 1.2:1 |
| Preferred leaf-to-spine oversubscription | 1:1 (non-blocking) |
| Measurement condition | All leaf downlink ports active at line rate |
| Applicability | All deployment phases (20,000 to 30,000 GPUs) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a leaf-to-spine oversubscription ratio of 1:1 (non-blocking) or provides a ratio between 1:1 and 1.2:1 with documented capacity analysis showing acceptable performance under all-reduce traffic patterns.
2. **Partial Compliance:** Vendor proposes oversubscription between 1.2:1 and 1.5:1 with engineering justification, workload placement constraints, and performance test results demonstrating acceptable GPU utilization.
3. **Non-Compliance:** Vendor proposes leaf-to-spine oversubscription exceeding 1.5:1, or does not document the oversubscription ratio.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-011
- REQ-TRN-SF-001

## References

- RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
