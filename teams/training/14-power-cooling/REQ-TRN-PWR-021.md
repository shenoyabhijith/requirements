# Requirement: REQ-TRN-PWR-021

## Title

Sustained Power Capacity for High-Utilization GPU Training Clusters

## Requirement Statement

The power infrastructure **SHALL** deliver continuous electrical capacity sufficient to sustain a minimum of 20,000 GPUs operating at 100% utilization simultaneously, with no thermal or electrical derating, for a minimum duration of 72 consecutive hours under full training workload conditions.

## Rationale

Large-scale distributed training jobs run for days or weeks with all GPUs drawing near-peak power continuously. Unlike inferencing workloads that exhibit variable demand, training workloads sustain high utilization across the entire cluster for extended periods. Power infrastructure that is sized for average rather than sustained peak demand risks breaker trips, thermal derating, or forced workload throttling that extends job completion time and wastes GPU-hours.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum GPU count supported at full power | 20,000 GPUs at 100% utilization |
| Sustained duration without derating | 72 hours minimum continuous operation |
| Power delivery headroom above nameplate load | Minimum 15% above aggregate nameplate draw |
| Allowable voltage sag under full load | Shall not exceed 3% from nominal at any distribution point |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates power delivery architecture capable of sustaining 20,000 GPUs at 100% utilization for 72+ hours without derating, with documented headroom and voltage stability measurements.
2. **Partial Compliance:** Vendor provides capacity for full GPU count but cannot sustain 72 continuous hours without derating, or headroom is below 15%.
3. **Non-Compliance:** Vendor cannot demonstrate sustained full-load power delivery for the required GPU count, or voltage sag exceeds 3% under load.

## Dependencies

- REQ-TRN-PWR-023
- REQ-TRN-PWR-024

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- IEEE C57.12.00 — Standard for General Requirements for Liquid-Immersed Distribution, Power, and Regulating Transformers
- NFPA 70 — National Electrical Code
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
