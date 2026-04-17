# Requirement: REQ-TRN-CAB-002

## Title

Modular Cabling Growth Without Widespread Cable Replacement

## Requirement Statement

The cabling infrastructure **SHALL** support modular, incremental capacity growth such that adding GPU compute nodes to the fabric does not require replacement of more than 10% of existing installed cables in any affected zone or pod.

## Rationale

Replacing large portions of installed cabling during expansion introduces extended maintenance windows, increases risk of damaging adjacent active circuits, and disrupts running training jobs. A modular cabling architecture allows new capacity to be brought online by adding cables rather than replacing them, preserving GPU utilization and minimizing operational disruption during growth phases.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum cable replacement during expansion | Shall not exceed 10% of existing cables per zone |
| Modular growth unit | Pod or row level |
| Pre-provisioned patch panel ports | Minimum 50% spare capacity per patch field at initial build |
| Connector standardization | Uniform connector type within each cabling tier |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a modular cabling design where expansion within any zone or pod requires adding new cables only, with no more than 10% replacement of existing cables, and patch panels have documented spare capacity.
2. **Partial Compliance:** Vendor's design limits cable replacement to 20% or less per zone during expansion but requires some reconfiguration of existing patch fields.
3. **Non-Compliance:** Vendor's expansion approach requires widespread cable replacement exceeding 20% of installed cables or complete re-patching of existing pods.

## Dependencies

- REQ-TRN-CAB-001
- REQ-TRN-CAB-004

## References

- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
