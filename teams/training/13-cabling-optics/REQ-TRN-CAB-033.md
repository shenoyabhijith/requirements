# Requirement: REQ-TRN-CAB-033

## Title

Shared Optical Pathway Failure Blast Radius Evaluation

## Requirement Statement

The cabling design **SHALL** ensure that no single optical pathway failure (cable tray, conduit, or fiber trunk) affects more than 25% of the links in any single fabric tier. Shared optical pathways **SHALL** be documented with a failure blast radius analysis that identifies the maximum number of links, pods, and GPU compute nodes impacted by each single pathway failure.

## Rationale

Concentrating too many fiber paths in a single physical pathway creates a large failure blast radius where one physical event, such as a cable tray collapse or conduit damage, can disable a significant fraction of the training fabric. Limiting the blast radius to 25% of any tier ensures that the fabric retains sufficient bandwidth to continue or gracefully checkpoint training jobs during a pathway failure.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum links affected per pathway failure | 25% of links in any single fabric tier |
| Blast radius documentation | Required for every shared pathway segment |
| Failure scenarios analyzed | Cable tray failure, conduit damage, fiber trunk cut |
| Minimum pathway diversity for backbone trunks | 2 physically separated routes |
| Review frequency | Updated with each expansion phase |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a blast radius analysis for all shared pathways, no single pathway failure affects more than 25% of links in any tier, and at least two physically diverse routes exist for all backbone trunks.
2. **Partial Compliance:** Vendor provides blast radius documentation but one or two pathway segments affect between 25% and 35% of links in a tier, or pathway diversity covers at least 80% of backbone trunks.
3. **Non-Compliance:** Vendor does not provide blast radius analysis, or a single pathway failure can affect more than 35% of links in any tier, or no pathway diversity exists for backbone trunks.

## Dependencies

- REQ-TRN-CAB-029
- REQ-TRN-CAB-024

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
