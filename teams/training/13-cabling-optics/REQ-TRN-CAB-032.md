# Requirement: REQ-TRN-CAB-032

## Title

Deterministic Expansion Without Disruptive Rework of Live Paths

## Requirement Statement

The cabling infrastructure **SHALL** support deterministic expansion of GPU pods, spine tiers, and inter-pod links without requiring disconnection, re-routing, or re-termination of any active optical path. Expansion activities **SHALL NOT** reduce the operational bandwidth of any live fabric tier by more than 0% during the expansion window, and **SHALL** use pre-provisioned patch panel positions and pre-routed fiber pathways.

## Rationale

Training jobs may run for hours or days and cannot tolerate unplanned link removals. If expansion requires reworking live fiber paths, active training jobs face disruption, increasing job completion time and wasting GPU compute cycles. A deterministic expansion model with pre-provisioned positions ensures that growth is additive and non-disruptive to production workloads.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Impact on live fabric bandwidth during expansion | 0% reduction |
| Pre-provisioned patch panel positions | Required for all planned expansion phases |
| Pre-routed fiber pathways | Required for all planned expansion phases |
| Maximum expansion phases supported without rework | Minimum 3 phases (20K, 25K, 30K GPUs) |
| Expansion documentation | Detailed per-phase cabling plan required prior to initial deployment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a phased expansion plan covering at least three growth milestones with pre-provisioned panel positions and pre-routed pathways, and demonstrates zero impact on live bandwidth during each expansion phase.
2. **Partial Compliance:** Vendor supports expansion without rework for two of three phases, or pre-provisioned capacity covers at least 80% of expansion requirements with minor additions needed.
3. **Non-Compliance:** Vendor's expansion plan requires disconnection or re-routing of active paths, or no pre-provisioned capacity exists for expansion phases.

## Dependencies

- REQ-TRN-CAB-001
- REQ-TRN-CAB-025

## References

- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
