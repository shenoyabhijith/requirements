# Requirement: REQ-TRN-PWR-025

## Title

Rack Power Design with Branch Capacity and Redundancy Mapping

## Requirement Statement

Each rack position **SHALL** be served by a minimum of 2N redundant power feeds with documented branch circuit capacity, and the facility **SHALL** provide a complete rack-level redundancy map showing primary and backup feed assignments, upstream breaker allocations, and maximum allowable load per branch circuit for every rack in the deployment.

## Rationale

High-density GPU training racks can draw 40 kW or more per rack. Clear branch circuit capacity documentation and redundancy mapping are essential for safe loading, maintenance planning, and avoiding oversubscription of shared upstream circuits. Without explicit mapping, operators risk overloading branch circuits during rack provisioning or losing more racks than expected during a single feeder failure.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Redundancy level | Minimum 2N redundant power feeds per rack |
| Branch circuit documentation | Complete mapping of every rack to its branch circuits, upstream breakers, and transformers |
| Maximum branch circuit loading | **SHALL NOT** exceed 80% of branch circuit rated capacity under normal operation |
| Failover capacity | Each redundant feed **SHALL** independently support 100% of rack load upon loss of the other feed |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides 2N redundant feeds per rack, complete rack-to-branch-to-breaker-to-transformer mapping, branch loading under 80%, and demonstrated single-feed failover capability.
2. **Partial Compliance:** Vendor provides redundant feeds but lacks complete mapping documentation, or branch loading exceeds 80% on some circuits.
3. **Non-Compliance:** Vendor provides single-feed racks, cannot produce redundancy maps, or cannot sustain rack load on a single feed during failover.

## Dependencies

- REQ-TRN-PWR-024

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- NFPA 70 — National Electrical Code, Article 210 (Branch Circuits)
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems in Industrial and Commercial Facilities
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
