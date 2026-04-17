# Requirement: REQ-TRN-PWR-001

## Title

Electrical and Cooling Capacity for 20,000 GPUs with Expansion Path to 30,000

## Requirement Statement

The power and cooling infrastructure **SHALL** be designed and provisioned to support the full electrical and thermal load of a minimum of 20,000 NVIDIA GPUs, inclusive of all associated network, storage, and ancillary systems, and **SHALL** include a defined expansion path to at least 30,000 GPUs without requiring replacement of primary electrical switchgear, transformers, or central cooling plant equipment.

## Rationale

Large-scale AI training clusters grow incrementally as business demand and GPU availability increase. Designing the initial infrastructure with a clear expansion path protects the capital investment and avoids costly retrofit of core utility systems. Failure to plan for growth forces disruptive shutdowns and redesigns that delay capacity additions and reduce GPU utilization during transitions.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU capacity | Minimum 20,000 NVIDIA GPUs |
| Expansion GPU capacity | Minimum 30,000 NVIDIA GPUs |
| Primary switchgear reuse | 100% of initial primary switchgear usable at 30,000-GPU scale |
| Transformer headroom | Minimum 50% additional capacity beyond 20,000-GPU load |
| Central cooling plant reuse | 100% of initial central cooling plant usable at 30,000-GPU scale |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a capacity plan demonstrating that the initial electrical and cooling infrastructure supports 20,000 GPUs at full load and includes documented, field-expandable provisions (spare breaker positions, pre-sized piping, modular cooling capacity) for growth to 30,000 GPUs without replacing primary switchgear, transformers, or central cooling plant.
2. **Partial Compliance:** Vendor supports 20,000 GPUs but the expansion path to 30,000 GPUs requires partial replacement or significant modification of primary electrical or cooling equipment.
3. **Non-Compliance:** Vendor cannot demonstrate support for 20,000 GPUs at full load, or the expansion path requires complete redesign of core utility infrastructure.

## Dependencies

- REQ-TRN-PWR-002
- REQ-TRN-PWR-005
- REQ-TRN-PWR-011

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- ASHRAE TC 9.9, Thermal Guidelines for Data Processing Environments
- IEEE Std 3006.5, Recommended Practice for Analyzing Reliability Data
- NFPA 70, National Electrical Code

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
