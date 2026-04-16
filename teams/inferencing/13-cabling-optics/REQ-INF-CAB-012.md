# Requirement: REQ-INF-CAB-012

## Title

Spare Cabling and Optic Capacity for Scaling and Failure Recovery

## Requirement Statement

The cabling infrastructure **SHALL** maintain a minimum of 20% spare transceiver slots and 30% spare fiber strands across all fabric tiers at steady-state operation. On-site spare transceivers **SHALL** be stocked at a minimum of 5% of the active installed count or 10 units per type, whichever is greater. Spare capacity **SHALL** enable restoration of any single failed link within 30 minutes using on-site inventory.

## Rationale

Inference services require high availability, and transceiver failures or fiber damage must be resolved quickly to avoid sustained service degradation. Without pre-provisioned spare capacity and on-site inventory, failure recovery depends on procurement lead times that can extend outages from minutes to days. Spare strands also support incremental scaling without waiting for new fiber installation.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare transceiver slots | 20% of total slots per tier |
| Minimum spare fiber strands | 30% of active strand count per tier |
| On-site spare transceiver stock | 5% of active count or 10 units per type, whichever is greater |
| Maximum single-link restoration time | 30 minutes using on-site spares |
| Spare inventory tracking | Documented in asset management system |

## Compliance Criteria

1. **Full Compliance:** Vendor provides 20% spare transceiver slots, 30% spare fiber strands, on-site spares meeting the 5%/10-unit threshold, documented inventory tracking, and demonstrates 30-minute single-link restoration.
2. **Partial Compliance:** Vendor provides 10%-19% spare slots or 20%-29% spare strands, or on-site stock is below threshold but available within 4 hours.
3. **Non-Compliance:** Vendor provides less than 10% spare slots, less than 20% spare strands, or no on-site spare inventory plan.

## Dependencies

- REQ-INF-CAB-005
- REQ-INF-CAB-004

## References

- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure
- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
