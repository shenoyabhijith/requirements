# Requirement: REQ-TRN-PWR-001

## Title

Rack Power Envelopes for Training Network Equipment

## Requirement Statement

The training network infrastructure **SHALL** define maximum steady-state rack power envelopes for each supported network equipment tier such that planned steady-state utilization does not exceed 80% of provisioned rack power when switches are populated with their intended optics.

## Rationale

Training fabrics concentrate switching bandwidth and optical power density more aggressively than most service environments, which makes uncontrolled rack power assumptions a scaling and reliability risk. Defined rack power envelopes with explicit headroom support safe deployment, predictable cooling design, and repeatable expansion of high-density training pods.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum steady-state utilization | 80% of provisioned rack power |
| Planning basis | Full intended optics population included |
| Headroom requirement | 20% minimum reserved capacity |
| Coverage | Top-of-rack, leaf, spine, and high-density backend switching tiers |

## Compliance Criteria

1. **Full Compliance:** Vendor provides rack-level power envelopes for all required network tiers and shows steady-state utilization at or below 80% with full intended optics population.
2. **Partial Compliance:** Vendor provides rack power data for some but not all required tiers, or projected utilization exceeds 80% by no more than 10 percentage points.
3. **Non-Compliance:** Vendor does not define rack power envelopes by tier, or planned steady-state utilization exceeds 90% of provisioned rack power.

## Dependencies

- None

## References

- OCP Open Rack V3.1
- EN 50600
- `research/topics/power-cooling-network-switches.md`

---

*Author: Karthik*  
*Team: Training*  
*Date Created: 2026-04-24*  
*Last Updated: 2026-04-24*  
*Status: Draft*
