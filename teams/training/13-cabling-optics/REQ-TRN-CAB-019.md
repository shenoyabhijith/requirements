# Requirement: REQ-TRN-CAB-019

## Title

Single Pathway Failure Shall Not Isolate Entire Production Environment

## Requirement Statement

The cabling infrastructure **SHALL** be designed such that the failure of any single cable pathway, tray, conduit, or patch panel does not isolate the entire production GPU compute environment or reduce aggregate backbone bandwidth by more than 25%.

## Rationale

A cabling design where a single pathway failure can isolate the entire production environment represents an unacceptable risk for an infrastructure supporting 20,000 GPUs. Distributed training workloads require continuous inter-node connectivity; a full isolation event would terminate all active training jobs and require a complete restart, wasting significant GPU-hours and delaying research timelines.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Single pathway failure impact on isolation | Shall not isolate the entire production environment |
| Maximum backbone bandwidth reduction per single failure | 25% |
| Minimum independent pathway groups per backbone tier | 2 |
| Patch panel single-point-of-failure avoidance | No single patch panel terminating more than 25% of backbone capacity |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates through design documentation and failure analysis that no single pathway, tray, conduit, or patch panel failure isolates the production environment or reduces backbone bandwidth by more than 25%, with at least two independent pathway groups per backbone tier.
2. **Partial Compliance:** Vendor meets the non-isolation requirement but a single pathway failure can reduce backbone bandwidth by more than 25% but less than 50%, or some patch panels terminate more than 25% of backbone capacity.
3. **Non-Compliance:** Vendor's design contains single points of failure where a pathway, tray, or patch panel failure could isolate the production environment, or a single failure reduces backbone bandwidth by more than 50%.

## Dependencies

- REQ-TRN-CAB-018
- REQ-TRN-CAB-017

## References

- TIA-942 Telecommunications Infrastructure Standard for Data Centers (Tier 3 and Tier 4 pathway redundancy)
- TIA-569 Telecommunications Pathways and Spaces
- IEEE 802.3df (link aggregation and redundancy)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
