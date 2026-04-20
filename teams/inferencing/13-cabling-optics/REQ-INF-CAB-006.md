# Requirement: REQ-INF-CAB-006

## Title

Service-Zone Segmentation and Fault-Domain Isolation in Cabling Design

## Requirement Statement

The cabling infrastructure **SHALL** segment optical pathways by service zone such that each inference service zone is served by physically independent cable pathways and patch fields. A single pathway failure **SHALL NOT** affect more than one service zone, and no service zone **SHALL** share more than 25% of its backbone fiber strands with any other service zone.

## Rationale

Inference environments serve multiple client-facing services from distinct GPU pools organized into service zones. If cabling pathways are shared without segmentation, a single cable tray failure or conduit breach can disrupt multiple independent services simultaneously. Fault-domain isolation at the cabling layer limits the blast radius of physical failures and preserves service availability for unaffected zones.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Pathway independence per service zone | Physically independent cable pathways and patch fields |
| Maximum cross-zone backbone fiber sharing | 25% of strands per zone |
| Maximum service zones affected per pathway failure | 1 zone |
| Minimum service zones supported | Aligned with logical service zone count |
| Fault-domain documentation | Required per TIA-606 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates physically independent pathways per service zone, no single pathway failure affects more than one zone, and cross-zone fiber sharing does not exceed 25% per zone.
2. **Partial Compliance:** Vendor provides pathway segmentation for at least 80% of service zones, or cross-zone sharing is between 25% and 35% for select zones.
3. **Non-Compliance:** Vendor does not segment pathways by service zone, a single pathway failure can affect more than one zone, or cross-zone sharing exceeds 35%.

## Dependencies

- REQ-TRN-CAB-018
- REQ-INF-CAB-003

## References

- TIA-568 Structured Cabling Standard
- TIA-569 Telecommunications Pathways and Spaces
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
