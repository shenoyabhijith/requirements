# Requirement: REQ-TRN-SF-001

## Title

Minimum Non-Blocking Bisection Bandwidth for Training Switching Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum non-blocking bisection bandwidth of 400 Tbps across the GPU interconnect fabric to sustain full-rate collective operations across all active GPU compute nodes during distributed training.

## Rationale

Distributed training generates all-to-all traffic patterns during collective operations such as all-reduce and all-gather, where every GPU compute node communicates with every other node simultaneously. Any reduction in bisection bandwidth directly extends gradient synchronization time, reducing GPU utilization across the entire 20,000-GPU cluster. Non-blocking 1:1 oversubscription at the leaf-to-spine tier is the consensus baseline for training fabrics because training collectives cannot tolerate bandwidth contention at any network tier.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum bisection bandwidth | 400 Tbps |
| Oversubscription ratio (leaf-to-spine) | 1:1 (non-blocking) |
| Per-port minimum line rate | 400 Gbps |
| Fabric latency (port-to-port, single hop) | Shall not exceed 2 microseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a non-blocking fabric architecture with measured bisection bandwidth meeting or exceeding 400 Tbps at full load, with 1:1 oversubscription at the leaf-to-spine tier, verified under all-reduce traffic patterns representative of distributed training.
2. **Partial Compliance:** Fabric achieves 80-99% of specified bisection bandwidth under full load, or leaf-to-spine oversubscription is between 1:1 and 1.2:1, with documented justification for the deviation.
3. **Non-Compliance:** Fabric cannot sustain 80% of specified bisection bandwidth under training collective traffic patterns, or exhibits oversubscription above 1.2:1 at the leaf-to-spine tier.

## Dependencies

- None

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- OCP Future Technologies — AI Networking Specifications
- `research/topics/switching-fabric-performance.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
