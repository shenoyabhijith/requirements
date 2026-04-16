# Requirement: REQ-TRN-SL-025

## Title

Non-Disruptive Capacity Expansion with Bounded Performance Impact

## Requirement Statement

The physical design **SHALL** permit the addition of leaf and spine capacity without materially degrading the performance of existing training clusters, with less than 5% throughput impact during expansion.

## Rationale

Training jobs run continuously for days or weeks. Expanding the fabric by adding leaf or spine switches must not cause sustained performance degradation to in-progress training runs. Limiting throughput impact to less than 5% ensures that expansion activities do not invalidate training checkpoints or extend job completion time beyond acceptable bounds.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum throughput impact during expansion | Less than 5% |
| Expansion scope | Addition of leaf switches, spine switches, or both |
| Impact measurement baseline | Steady-state throughput of existing training clusters prior to expansion |
| Traffic preservation | Existing traffic flows shall not be black-holed or rerouted through congested paths during expansion |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates that adding leaf or spine switches to a live training fabric causes less than 5% throughput degradation to existing workloads, with no traffic black-holes or persistent rerouting through congested paths.
2. **Partial Compliance:** Vendor achieves less than 10% throughput impact during expansion, or limits impact to less than 5% but requires a brief (under 60-second) convergence event.
3. **Non-Compliance:** Expansion causes throughput degradation exceeding 10%, or produces traffic disruption lasting more than 60 seconds to existing training clusters.

## Dependencies

- REQ-TRN-SL-024

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
