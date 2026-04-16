# Requirement: REQ-TRN-PWR-027

## Title

Cooling Design Based on Worst-Case Conditions Not Average Utilization

## Requirement Statement

The cooling system design **SHALL** be based on worst-case simultaneous thermal output at maximum ambient conditions, not on average utilization or statistical diversity assumptions, and **SHALL** maintain all equipment within manufacturer-specified operating temperature ranges when outdoor ambient temperature reaches the 0.4% ASHRAE design dry-bulb condition for the facility location.

## Rationale

Training workloads drive sustained 100% GPU utilization across entire clusters for days or weeks. Cooling designs that rely on average utilization assumptions or statistical load diversity will fail during peak ambient conditions coinciding with full training load. Sizing to worst-case ensures uninterrupted training runs during extreme weather events and prevents costly thermal shutdowns that waste GPU-hours and delay model convergence.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Design thermal load | 100% of worst-case simultaneous equipment thermal output, no diversity factor applied |
| Ambient design condition | 0.4% ASHRAE design dry-bulb temperature for the facility location |
| Equipment temperature compliance | All equipment **SHALL** remain within manufacturer-specified operating ranges under design conditions |
| Cooling capacity degradation | Cooling system **SHALL NOT** derate more than 5% at the design ambient condition relative to rated capacity |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides cooling design sized to worst-case thermal load at 0.4% ASHRAE design ambient, with documentation confirming no diversity factor, and demonstrates equipment remains within operating ranges at design conditions.
2. **Partial Compliance:** Vendor designs to worst-case thermal load but applies diversity factors, or cooling capacity derates more than 5% at design ambient.
3. **Non-Compliance:** Vendor cooling design uses average utilization assumptions, or equipment exceeds manufacturer-specified temperature limits at design ambient conditions.

## Dependencies

- REQ-TRN-PWR-026

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- ASHRAE Fundamentals Handbook — Climatic Design Information
- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
