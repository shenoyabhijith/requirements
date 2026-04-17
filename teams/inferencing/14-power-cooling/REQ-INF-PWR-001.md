# Requirement: REQ-INF-PWR-001

## Title

Power Capacity for Reliable User-Facing GPU Services Under Steady-State and Burst

## Requirement Statement

The power infrastructure **SHALL** deliver continuous electrical capacity to support all GPU compute nodes, network equipment, and service-layer components under steady-state inferencing load, and **SHALL** accommodate burst demand of up to 130% of steady-state power draw for a minimum of 15 minutes without tripping protective devices, derating, or degrading service availability.

## Rationale

Inferencing workloads exhibit variable demand patterns driven by user-facing request traffic, with predictable steady-state baselines punctuated by burst events during peak usage. Power infrastructure that cannot absorb burst demand without protective device trips causes service outages visible to end users. Sizing for burst capacity ensures uninterrupted inference service during traffic spikes while avoiding over-provisioning for rare worst-case scenarios.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Steady-state capacity | 100% of aggregate nameplate draw for all GPU, network, and service-layer equipment |
| Burst capacity | 130% of steady-state power draw for a minimum of 15 minutes |
| Protective device behavior | No breaker trips or fuse operations during burst events |
| Voltage stability during burst | Voltage sag **SHALL NOT** exceed 3% from nominal at any distribution point |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates power delivery sustaining steady-state load plus 130% burst for 15 minutes without trips, derating, or voltage sag exceeding 3%.
2. **Partial Compliance:** Vendor supports steady-state load but burst capacity is below 130% or sustainable for less than 15 minutes.
3. **Non-Compliance:** Vendor cannot sustain steady-state load without derating, or protective devices trip during burst events.

## Dependencies

- REQ-INF-PWR-003

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- NFPA 70 — National Electrical Code
- IEEE C57.12.00 — Standard for General Requirements for Liquid-Immersed Distribution, Power, and Regulating Transformers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
