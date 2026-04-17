# Requirement: REQ-TRN-PWR-005

## Title

Engineering Assumptions for Peak Load, Diversity Factor, Reserve Capacity, and Growth Margin

## Requirement Statement

Power and cooling systems **SHALL** be sized using documented engineering assumptions that explicitly define peak load per rack class, electrical and thermal diversity factors, reserve capacity margin, and growth margin, with each assumption traceable to measured data or industry-accepted reference values.

## Rationale

Undocumented or inconsistent sizing assumptions lead to either over-provisioning that wastes capital or under-provisioning that creates operational risk. AI GPU clusters exhibit distinct load profiles — near-unity diversity during large collective operations and high peak-to-average ratios during checkpoint and communication phases. Explicit, traceable assumptions ensure that infrastructure is right-sized for actual workload behavior.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Peak load definition | Watts per rack class at 100% GPU utilization |
| Electrical diversity factor | Documented per rack class, minimum 0.85 for GPU racks |
| Thermal diversity factor | Documented per rack class, minimum 0.85 for GPU racks |
| Reserve capacity margin | Minimum 10% above diversified peak load |
| Growth margin | Minimum 20% above initial deployment load |
| Assumption traceability | Each value referenced to measured data or published standard |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a sizing document with explicit values for peak load, diversity factors, reserve margin (minimum 10%), and growth margin (minimum 20%), with each assumption traceable to measured data or a published standard.
2. **Partial Compliance:** Vendor provides sizing assumptions but one or more values lack traceability, or reserve or growth margins fall below the specified minimums.
3. **Non-Compliance:** Vendor does not document sizing assumptions, or uses a single undifferentiated load estimate without diversity, reserve, or growth factors.

## Dependencies

- REQ-TRN-PWR-003
- REQ-TRN-PWR-004
- REQ-TRN-PWR-019

## References

- ASHRAE TC 9.9, IT Equipment Power Trends
- IEEE Std 3006.2, Recommended Practice for Evaluating the Reliability of Existing Industrial and Commercial Power Systems
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
