# Requirement: REQ-TRN-PWR-022

## Title

Electrical Design for Prolonged Synchronized Compute-Intensive Workloads

## Requirement Statement

The electrical distribution system **SHALL** be designed to handle prolonged synchronized power draw from compute-intensive training workloads, with all branch circuits, bus ducts, transformers, and switchgear rated for continuous duty at a minimum of 100% nameplate capacity without requiring load rotation or scheduled power cycling.

## Rationale

Synchronized training workloads such as all-reduce and all-gather operations cause correlated power spikes across thousands of GPUs simultaneously. Electrical systems designed for diversified loads may experience overheating, harmonic distortion, or protective device nuisance trips when the entire cluster draws peak power in lockstep. Designing for continuous duty at full nameplate prevents thermal degradation of conductors, connections, and protective devices during multi-day training runs.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Continuous duty rating | 100% of nameplate for all branch circuits, bus ducts, transformers, and switchgear |
| Harmonic distortion tolerance | Total harmonic distortion (THD) **SHALL NOT** exceed 5% at the point of common coupling per IEEE 519 |
| Conductor temperature rise | **SHALL NOT** exceed rated insulation temperature under sustained full-load conditions |
| Protective device coordination | All protective devices **SHALL** be coordinated to avoid nuisance trips under synchronized full-load draw |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates electrical distribution rated for continuous 100% nameplate operation, with THD within IEEE 519 limits, proper conductor derating, and coordinated protective devices under synchronized load conditions.
2. **Partial Compliance:** Vendor meets continuous duty ratings but cannot demonstrate harmonic compliance or protective device coordination under synchronized load.
3. **Non-Compliance:** Vendor electrical design relies on load diversity assumptions, requires load rotation, or cannot sustain full nameplate capacity continuously.

## Dependencies

- REQ-TRN-PWR-021

## References

- IEEE 519 — Standard for Harmonic Control in Electric Power Systems
- NFPA 70 — National Electrical Code
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
