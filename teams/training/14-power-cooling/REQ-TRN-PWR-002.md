# Requirement: REQ-TRN-PWR-002

## Title

Cooling Qualification for Dense Training Network Deployments

## Requirement Statement

The training network infrastructure **SHALL** document an approved cooling model for each supported switch platform and optics population, and each approved model shall maintain switch inlet temperatures between 18 and 27 degrees Celsius under full intended network load.

## Rationale

Training networks can place thousands of high-power optical modules and dense switching tiers into compact physical footprints, making cooling assumptions central to successful deployment. Explicit qualification of the cooling model reduces thermal risk, protects hardware life, and supports stable performance for long-running distributed training jobs.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Approved cooling models | Air cooling, liquid cooling, or both, documented per platform |
| Inlet temperature range | 18 to 27 degrees Celsius under full intended load |
| Validation condition | Full intended optics population installed |
| Coverage | 100% of supported switch platforms used in training deployments |

## Compliance Criteria

1. **Full Compliance:** Vendor documents the approved cooling model for every supported switch platform and demonstrates inlet temperatures remain within 18 to 27 degrees Celsius at full intended load.
2. **Partial Compliance:** Vendor documents cooling assumptions for most supported platforms but lacks full-load evidence for some configurations, or thermal performance exceeds 27 degrees Celsius by no more than 3 degrees.
3. **Non-Compliance:** Vendor does not define cooling qualification per platform, or supported configurations cannot remain within the stated inlet temperature range at full intended load.

## Dependencies

- None

## References

- ASHRAE TC 9.9
- EN 50600
- `research/topics/power-cooling-network-switches.md`

---

*Author: Karthik*  
*Team: Training*  
*Date Created: 2026-04-24*  
*Last Updated: 2026-04-24*  
*Status: Draft*
