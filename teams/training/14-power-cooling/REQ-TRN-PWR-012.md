# Requirement: REQ-TRN-PWR-012

## Title

Expansion Without Disruption to Adjacent Production Operations

## Requirement Statement

The power and cooling infrastructure **SHALL** permit expansion of capacity — including installation of additional electrical distribution, cooling equipment, and piping — while adjacent production racks remain energized, cooled, and operational, with no planned downtime exceeding 15 minutes per affected fault domain per expansion phase.

## Rationale

AI training jobs run continuously for days or weeks, and unplanned interruptions waste significant GPU-hours and may corrupt training state. Expansion activities that require extended shutdown of adjacent production areas impose unacceptable cost and risk. The infrastructure design must include isolation points, bypass paths, and construction access that enable concurrent expansion and production operations.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum planned downtime per fault domain per expansion | 15 minutes |
| Production availability during expansion | 99.9% per adjacent fault domain |
| Electrical isolation points | Provided at each fault-domain boundary |
| Mechanical isolation valves | Provided at each cooling zone boundary |
| Construction access | Dedicated pathways that do not traverse active production white space |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides an expansion plan demonstrating that all electrical and mechanical additions can be performed while adjacent production operates with no more than 15 minutes planned downtime per fault domain, with documented isolation points, bypass paths, and dedicated construction access.
2. **Partial Compliance:** Vendor can expand with limited disruption but planned downtime may exceed 15 minutes for one or more fault domains, or construction access requires traversal of active production space.
3. **Non-Compliance:** Expansion requires extended shutdown (more than 1 hour) of adjacent production areas, or no concurrent-expansion plan is provided.

## Dependencies

- REQ-TRN-PWR-002
- REQ-TRN-PWR-006
- REQ-TRN-PWR-017

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- IEEE Std 3006.7, Recommended Practice for Determining the Reliability of 7×24 Continuous Power Systems
- NFPA 70E, Standard for Electrical Safety in the Workplace

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
