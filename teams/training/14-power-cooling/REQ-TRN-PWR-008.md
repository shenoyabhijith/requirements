# Requirement: REQ-TRN-PWR-008

## Title

Power Distribution Sufficient for Current Loads and Future Rack-Density Growth

## Requirement Statement

The power distribution system — from switchgear through panelboards to rack-level power distribution units — **SHALL** be sized to deliver the current per-rack power demand and **SHALL** include capacity headroom of at least 30% above initial deployment load to accommodate future rack-density increases without replacing distribution infrastructure.

## Rationale

GPU compute node power consumption increases with each hardware generation, and rack densities in AI datacenters are rising rapidly. A power distribution system that is fully loaded at initial deployment cannot accommodate denser hardware refreshes without costly retrofits. Providing headroom in busbars, cables, breakers, and rack PDUs ensures that density growth is a configuration change rather than a construction project.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial per-rack power delivery | Minimum 40 kW per rack average |
| High-density rack support | Minimum 100 kW per rack for GPU compute racks |
| Distribution headroom | Minimum 30% above initial deployment load at each distribution tier |
| Busbar and cable sizing | Rated for full buildout load plus 30% headroom |
| Rack PDU capacity | Minimum 2 × redundant PDUs per rack, each rated for full rack load |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides single-line diagrams showing distribution capacity at each tier with at least 30% headroom above initial deployment load, rack PDUs rated for full rack load in redundant configuration, and documentation of growth capacity at each distribution tier.
2. **Partial Compliance:** Vendor provides adequate initial capacity but headroom is less than 30% at one or more distribution tiers, or rack PDU sizing does not support full redundancy at maximum rack density.
3. **Non-Compliance:** Distribution system is sized only for initial deployment load with no documented headroom, or rack-level power delivery cannot support the specified minimum per-rack demands.

## Dependencies

- REQ-TRN-PWR-001
- REQ-TRN-PWR-003
- REQ-TRN-PWR-005

## References

- NFPA 70, National Electrical Code
- IEEE Std 3006.2, Recommended Practice for Evaluating the Reliability of Existing Industrial and Commercial Power Systems
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
