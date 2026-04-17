# Requirement: REQ-TRN-PWR-007

## Title

Single Major Component Failure Shall Not Isolate Entire Production Environment

## Requirement Statement

The power and cooling infrastructure **SHALL** be designed so that the failure of any single major component — including but not limited to a utility transformer, UPS module, generator, chiller, cooling distribution unit, or primary pump — **SHALL NOT** result in the loss of power or cooling to the entire production environment.

## Rationale

AI training jobs running across thousands of GPUs represent significant compute investment measured in GPU-hours. A single-point-of-failure in the power or cooling chain that isolates the entire production environment causes total job loss, wastes GPU-hours, and may corrupt checkpoint data. N+1 or 2N redundancy at the major-component level ensures that any single failure is absorbed without cluster-wide impact.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum capacity loss per single component failure | 12.5% of total production environment |
| Redundancy minimum — UPS | N+1 per fault domain |
| Redundancy minimum — generators | N+1 per fault domain |
| Redundancy minimum — chillers or cooling plant | N+1 per fault domain |
| Redundancy minimum — CDUs or pumps | N+1 per fault domain |
| Automatic transfer time — electrical | 10 seconds or less (UPS covers gap) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates through single-line diagrams and failure-mode analysis that no single major component failure causes loss of power or cooling to more than 12.5% of total production capacity, and that N+1 redundancy exists for all specified component classes.
2. **Partial Compliance:** Vendor provides N+1 redundancy for most component classes but one class (e.g., CDUs) lacks N+1 protection, or a single failure could affect more than 12.5% but less than 25% of production capacity.
3. **Non-Compliance:** A single major component failure can result in loss of power or cooling to the entire production environment, or no redundancy analysis is provided.

## Dependencies

- REQ-TRN-PWR-006
- REQ-TRN-PWR-008
- REQ-TRN-PWR-009

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers (Tier ratings)
- IEEE Std 3006.5, Recommended Practice for Analyzing Reliability Data
- NFPA 110, Standard for Emergency and Standby Power Systems
- IEEE Std 446, Recommended Practice for Emergency and Standby Power Systems

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
