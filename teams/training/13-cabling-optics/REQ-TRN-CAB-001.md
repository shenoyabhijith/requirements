# Requirement: REQ-TRN-CAB-001

## Title

Structured Cabling Infrastructure for 20,000-GPU Deployment with 30,000-GPU Expansion

## Requirement Statement

The network infrastructure **SHALL** provide a structured cabling plant designed to support an initial deployment of 20,000 NVIDIA GPUs and **SHALL** accommodate expansion to at least 30,000 GPUs without requiring a redesign of the core cabling infrastructure, pathway routing, or backbone fiber distribution.

## Rationale

Large-scale GPU deployments grow incrementally as workload demand increases. A structured cabling plant that accounts for future expansion from the outset avoids costly retrofit projects that disrupt production traffic and extend deployment timelines. Planning the physical infrastructure for 30,000 GPUs ensures that capacity additions do not require re-pulling backbone fiber or relocating pathway infrastructure, protecting GPU utilization and job completion time during expansion phases.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU count supported | 20,000 GPUs |
| Expansion GPU count supported | 30,000 GPUs minimum |
| Backbone fiber capacity at initial build | Sized for 30,000-GPU buildout |
| Pathway fill ratio at initial deployment | Shall not exceed 60% of rated pathway capacity |
| Spare fiber strands | Minimum 40% spare dark fiber strands on backbone routes |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a structured cabling design with documented capacity for 20,000 GPUs at initial deployment and verified pathway, fiber count, and patch panel capacity to support 30,000 GPUs without backbone redesign or re-pull.
2. **Partial Compliance:** Vendor supports 20,000 GPUs but expansion to 30,000 GPUs requires partial backbone modifications or pathway additions in select areas.
3. **Non-Compliance:** Vendor's cabling design supports only the initial 20,000-GPU deployment with no documented expansion capacity, or expansion requires wholesale infrastructure replacement.

## Dependencies

- REQ-TRN-CAB-005
- REQ-TRN-CAB-009

## References

- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure
- TIA-569 Telecommunications Pathways and Spaces

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
