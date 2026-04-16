# Requirement: REQ-TRN-CAB-031

## Title

Spare Optical Capacity for Growth, Replacement, and Restoration

## Requirement Statement

The optical infrastructure **SHALL** maintain a minimum of 20% spare transceiver slots and 30% spare fiber strands across all fabric tiers at steady-state operation. Spare transceivers of each type deployed in the fabric **SHALL** be stocked on-site with a minimum quantity equal to 5% of the active installed count or 10 units per type, whichever is greater.

## Rationale

Transceiver failures and fiber damage are inevitable in large-scale training environments with thousands of optical links. Without adequate spare capacity, a cluster of transceiver failures or a fiber cut can reduce fabric bandwidth and degrade training job performance while replacements are procured. On-site spares and pre-provisioned capacity enable rapid restoration and support incremental growth without procurement delays.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare transceiver slots | 20% of total slots per tier |
| Minimum spare fiber strands | 30% of active strand count per tier |
| On-site spare transceiver stock | 5% of active count or 10 units per type, whichever is greater |
| Spare inventory tracking | Documented in asset management system |
| Maximum restoration time using on-site spares | 30 minutes per link |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates 20% spare transceiver slots, 30% spare fiber strands, on-site spare stock meeting the 5%/10-unit threshold, and documented inventory tracking with restoration achievable in 30 minutes per link.
2. **Partial Compliance:** Vendor provides 10%-19% spare transceiver slots or 20%-29% spare strands, or on-site spare stock is below the 5%/10-unit threshold but available within 4 hours.
3. **Non-Compliance:** Vendor provides less than 10% spare transceiver slots, less than 20% spare strands, or no on-site spare inventory plan.

## Dependencies

- REQ-TRN-CAB-023
- REQ-TRN-CAB-024

## References

- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure
- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
