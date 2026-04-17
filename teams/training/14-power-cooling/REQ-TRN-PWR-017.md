# Requirement: REQ-TRN-PWR-017

## Title

Isolation Points, Maintenance Bypass, and Service Access for All Critical Systems

## Requirement Statement

All critical power and cooling components **SHALL** be equipped with isolation points and maintenance bypass provisions that permit any single component to be removed from service for maintenance or replacement without de-energizing or de-cooling any production rack, and **SHALL** provide labeled, lockable disconnect means within 2 meters (6.5 feet) of each serviceable component.

## Rationale

Continuous operation of AI training workloads requires that routine and corrective maintenance on power and cooling equipment can be performed without production impact. Lockable isolation points and bypass provisions enable safe, concurrent maintenance by allowing technicians to isolate individual components while redundant capacity absorbs the load. Clear labeling and proximity of disconnects reduce human error during maintenance procedures.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation point coverage | 100% of critical power and cooling components |
| Maintenance bypass coverage | 100% of UPS modules, PDUs, CDUs, and cooling units |
| Disconnect proximity | Within 2 m (6.5 ft) of serviceable component |
| Disconnect type | Lockable, labeled with equipment ID and fault domain |
| Valve type for liquid systems | Lockable, labeled, with drain provision |
| Service access clearance | Minimum 1.2 m (4 ft) on serviceable sides |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides isolation points and maintenance bypass for 100% of critical power and cooling components, with lockable and labeled disconnects within 2 m, lockable valves with drain provisions for liquid systems, and minimum 1.2 m service clearance on serviceable sides.
2. **Partial Compliance:** Vendor provides isolation and bypass for most components but some components lack bypass capability, or disconnect proximity exceeds 2 m for some equipment.
3. **Non-Compliance:** Critical components lack isolation points or maintenance bypass, or maintenance of any single component requires de-energizing or de-cooling production racks.

## Dependencies

- REQ-TRN-PWR-007
- REQ-TRN-PWR-012
- REQ-TRN-PWR-014

## References

- NFPA 70, National Electrical Code, Article 110 (Requirements for Electrical Installations)
- NFPA 70E, Standard for Electrical Safety in the Workplace
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- IEEE Std 3006.7, Recommended Practice for Determining the Reliability of 7×24 Continuous Power Systems

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
