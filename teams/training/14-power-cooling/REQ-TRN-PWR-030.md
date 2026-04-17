# Requirement: REQ-TRN-PWR-030

## Title

Liquid Cooling Coolant Distribution, Leak Detection, Isolation, and Maintenance for Large-Scale Deployment

## Requirement Statement

The liquid cooling system **SHALL** provide coolant distribution with per-row isolation valves, continuous leak detection sensors at every joint and manifold connection, and maintenance isolation capability that allows any single row to be drained and serviced without interrupting coolant flow to adjacent rows, with leak detection response initiating automated isolation within 30 seconds of detection.

## Rationale

Large-scale training deployments with liquid-cooled GPU nodes require robust leak detection and isolation to prevent coolant leaks from damaging adjacent equipment or disrupting multi-day training jobs. Per-row isolation enables maintenance without draining entire halls, while automated leak response limits damage propagation. At the scale of 20,000+ GPUs, manual leak detection and response is too slow to prevent cascading equipment damage.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation granularity | Per-row isolation valves for coolant supply and return |
| Leak detection coverage | Continuous sensing at every joint, manifold connection, and under-rack drip tray |
| Automated isolation response time | Within 30 seconds of leak detection |
| Maintenance isolation | Single-row drain and service without interrupting adjacent rows |
| Leak detection sensitivity | Minimum detection of 1 mL/min leak rate |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates per-row isolation valves, continuous leak detection at all joints and manifolds with 1 mL/min sensitivity, automated isolation within 30 seconds, and single-row maintenance isolation capability.
2. **Partial Compliance:** Vendor provides leak detection and isolation but at pod-level rather than row-level granularity, or automated response exceeds 30 seconds.
3. **Non-Compliance:** Vendor lacks continuous leak detection, requires manual isolation, or cannot service individual rows without interrupting adjacent equipment.

## Dependencies

- REQ-TRN-PWR-029
- REQ-TRN-PWR-031

## References

- ASHRAE TC 9.9 (Liquid Cooling Guidelines for Datacom Equipment Centers)
- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- NFPA 75 (Standard for the Fire Protection of Information Technology Equipment)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
