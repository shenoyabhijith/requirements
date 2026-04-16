# Requirement: REQ-TRN-SL-033

## Title

Resilience to Single Component Failure Without Unacceptable Interruption

## Requirement Statement

The failure of a single leaf, spine, pathway, or patching segment **SHALL NOT** produce unacceptable interruption of the entire training environment.

## Rationale

Training jobs rely on continuous network connectivity across thousands of GPU compute nodes. A single component failure that disrupts the entire training environment forces global job restarts, wastes GPU hours, and invalidates checkpoints. The fabric must be designed with sufficient redundancy so that any single component failure is absorbed without environment-wide impact.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Component failure types | Single leaf switch, single spine switch, single cable pathway, single patch panel segment |
| Maximum traffic loss duration | Shall not exceed 500 milliseconds for any single component failure |
| Throughput degradation after failover | Shall not exceed 1/N of tier capacity, where N is the number of parallel components at that tier |
| Redundancy requirement | Minimum N+1 redundancy at each tier (leaf uplinks, spine switches, cable pathways) |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates that any single component failure (leaf, spine, pathway, or patch segment) causes traffic loss of 500 milliseconds or less, with throughput degradation limited to 1/N of tier capacity, validated through failure injection testing.
2. **Partial Compliance:** Vendor achieves failover within 1 second for single component failures, with throughput degradation bounded and documented.
3. **Non-Compliance:** Single component failure causes traffic disruption exceeding 1 second, or affects the entire training environment.

## Dependencies

- REQ-TRN-SL-032

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
