# Requirement: REQ-TRN-PWR-023

## Title

Power Delivery Capacity for Full-Load GPU, Network, and Storage Equipment

## Requirement Statement

The power delivery infrastructure **SHALL** provide aggregate capacity sufficient to support full simultaneous load from all GPU compute nodes, network switching equipment (leaf, spine, and superspine tiers), and storage systems, with a minimum of 20% aggregate capacity margin above the combined nameplate power draw of all installed equipment.

## Rationale

Training clusters require simultaneous full-power operation of GPUs, high-radix switches, and high-performance storage subsystems. Under-provisioning any single component category forces artificial constraints on cluster utilization. A 20% margin ensures capacity for transient inrush events, future equipment upgrades, and operational flexibility without requiring infrastructure rework.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Aggregate capacity margin | Minimum 20% above combined nameplate power of all GPU, network, and storage equipment |
| GPU power allocation | Full nameplate draw per GPU compute node, including associated NICs and memory |
| Network equipment power allocation | Full nameplate draw for all leaf, spine, and superspine switches including optics |
| Storage equipment power allocation | Full nameplate draw for all storage nodes and associated controllers |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates aggregate power capacity covering 120% or more of combined nameplate draw across GPU, network, and storage tiers, with per-tier breakdowns documented.
2. **Partial Compliance:** Vendor provides aggregate capacity with less than 20% margin, or does not separately account for network and storage equipment power.
3. **Non-Compliance:** Vendor cannot demonstrate sufficient aggregate capacity for full simultaneous load across all equipment categories.

## Dependencies

- REQ-TRN-PWR-021

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- NFPA 70 — National Electrical Code
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
