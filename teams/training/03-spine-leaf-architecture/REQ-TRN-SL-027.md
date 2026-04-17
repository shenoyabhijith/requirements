# Requirement: REQ-TRN-SL-027

## Title

Spine Capacity Sized for Peak East-West Traffic Demand

## Requirement Statement

Spine layer capacity for training workloads **SHALL** be sized for peak east-west traffic demand rather than average utilization alone, with minimum headroom of 20% above measured peak.

## Rationale

Training collective operations produce bursty, synchronized traffic that far exceeds average utilization levels. Sizing spine capacity to average demand leads to congestion during peak collective phases, causing GPU stalls and increased job completion time. A 20% headroom margin above measured peak absorbs traffic variations from changing model architectures and mixed workload scheduling.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Capacity sizing basis | Measured peak east-west traffic demand |
| Minimum headroom above measured peak | 20% |
| Measurement method | Traffic profiling under representative training workloads at target GPU count |
| Spine aggregate bandwidth | Shall meet or exceed 120% of measured peak aggregate east-west demand |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides spine tier capacity that equals or exceeds 120% of measured peak east-west traffic demand, validated through traffic profiling under representative training workloads.
2. **Partial Compliance:** Vendor provides spine tier capacity with 10% to 19% headroom above measured peak, with a documented plan for incremental spine capacity additions.
3. **Non-Compliance:** Spine tier capacity is sized to average utilization only, or headroom above measured peak is less than 10%.

## Dependencies

- REQ-TRN-SL-021
- REQ-TRN-SL-022

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
