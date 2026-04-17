# Requirement: REQ-TRN-PWR-004

## Title

Aggregate Load Accounting for GPU, Network, Storage, Management, and Building Systems

## Requirement Statement

The power and cooling capacity plan **SHALL** account for the aggregate electrical and thermal load of all system categories — GPU compute nodes, network switching and optics, storage systems, management and control-plane infrastructure, and building mechanical and lighting systems — with each category explicitly enumerated in the load schedule.

## Rationale

AI datacenter designs that size infrastructure only for GPU load underestimate total demand. Network switches, high-speed optics, storage arrays, management servers, and building systems contribute meaningful load that, if omitted, can cause circuit overloads or cooling shortfalls. Explicit enumeration ensures accurate provisioning and prevents stranded capacity or unplanned thermal events.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load categories enumerated | GPU compute, network, storage, management/control-plane, building mechanical/lighting |
| Network load estimate | Per-switch and per-optic power consumption included |
| Storage load estimate | Per-node and per-drive power consumption included |
| Building systems load | HVAC, lighting, fire suppression, security included |
| Load schedule granularity | Per-rack and per-row totals |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a load schedule that explicitly enumerates power and heat rejection for all five system categories at per-rack and per-row granularity, with documented assumptions for each category.
2. **Partial Compliance:** Vendor provides a load schedule that covers GPU and network loads but uses a single lump-sum estimate for remaining categories without per-rack granularity.
3. **Non-Compliance:** Vendor provides only GPU compute load estimates without accounting for network, storage, management, or building system loads.

## Dependencies

- REQ-TRN-PWR-003
- REQ-TRN-PWR-005
- REQ-TRN-PWR-019

## References

- ASHRAE TC 9.9, Thermal Guidelines for Data Processing Environments
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- IEEE Std 3006.2, Recommended Practice for Evaluating the Reliability of Existing Industrial and Commercial Power Systems

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
