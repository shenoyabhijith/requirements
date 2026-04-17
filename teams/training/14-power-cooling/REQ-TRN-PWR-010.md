# Requirement: REQ-TRN-PWR-010

## Title

Cooling Architecture Identification and Required Infrastructure Provisions

## Requirement Statement

The design **SHALL** identify the cooling architecture — air-cooled, direct liquid-cooled, or hybrid — for each rack class and **SHALL** provide the corresponding infrastructure, including but not limited to chilled-water piping, coolant distribution units, rear-door heat exchangers, in-row cooling units, or direct-to-chip liquid cooling manifolds, sized and routed for the full buildout capacity.

## Rationale

GPU compute racks at densities above 40 kW typically require liquid or hybrid cooling to maintain safe operating temperatures. The choice of cooling architecture drives infrastructure requirements such as piping, CDU placement, leak detection, and floor loading. Identifying the architecture early and provisioning the infrastructure for full buildout avoids costly mid-deployment retrofits and ensures each rack class receives appropriate thermal management.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Rack classes requiring architecture identification | GPU compute, network/spine, storage, management |
| Air-cooled rack density limit | Maximum 20 kW per rack without supplemental cooling |
| Liquid cooling supply temperature | Per manufacturer specification, typically 35–45°C for warm-water direct liquid cooling |
| Piping capacity | Sized for full buildout flow rate plus 20% margin |
| CDU redundancy | N+1 per cooling zone |
| Leak detection | Required for all liquid cooling distribution paths |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor identifies the cooling architecture for each rack class, provides infrastructure sized for full buildout with 20% piping margin, includes N+1 CDU redundancy per zone, and installs leak detection on all liquid distribution paths.
2. **Partial Compliance:** Vendor identifies the cooling architecture and provides initial infrastructure but piping or CDU capacity is not sized for full buildout, or leak detection coverage is incomplete.
3. **Non-Compliance:** Vendor does not identify the cooling architecture per rack class, or does not provide the infrastructure required for the selected architecture.

## Dependencies

- REQ-TRN-PWR-009
- REQ-TRN-PWR-011
- REQ-TRN-PWR-014

## References

- ASHRAE TC 9.9, Liquid Cooling Guidelines for Datacom Equipment Centers
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- IEEE Std 3006.7, Recommended Practice for Determining the Reliability of 7×24 Continuous Power Systems

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
