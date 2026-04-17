# Requirement: REQ-TRN-CAB-015

## Title

Accessible, Labeled, and Documented Patch Fields and Cross-Connects

## Requirement Statement

All patch fields and cross-connect facilities **SHALL** be labeled in accordance with TIA-606 Class 3 or higher administration standards, with machine-readable labels (barcode or QR code) on every patch panel port, and **SHALL** maintain an up-to-date electronic cable management database that reflects the as-built state within 24 hours of any change.

## Rationale

In a facility with tens of thousands of optical and copper connections, the absence of consistent labeling and up-to-date records makes fault isolation slow, increases the risk of cross-connection errors, and extends mean time to repair. Machine-readable labels and an electronic database enable operators to quickly locate and verify connections, which is critical when a link failure is disrupting an active training job involving thousands of GPUs.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Labeling standard | TIA-606 Class 3 or higher |
| Label type | Machine-readable (barcode or QR code) on every port |
| Database update latency | Within 24 hours of any change |
| Label durability | Shall remain legible for a minimum of 10 years under data center conditions |
| Information per label | Port ID, destination, cable type, network plane |
| Machine-readable labels | Labels include machine-readable encoding (barcode or QR code) for automated scanning |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor implements TIA-606 Class 3 or higher labeling on all patch panel ports with machine-readable labels, maintains an electronic cable management database updated within 24 hours of changes, and labels include port ID, destination, cable type, and network plane.
2. **Partial Compliance:** Vendor labels all ports but uses human-readable only labels, or database updates occur within 72 hours rather than 24 hours.
3. **Non-Compliance:** Vendor does not implement a consistent labeling scheme, does not provide machine-readable labels, or does not maintain an electronic cable management database.

## Dependencies

- REQ-TRN-CAB-008
- REQ-TRN-CAB-020

## References

- TIA-606 Administration Standard for Telecommunications Infrastructure
- TIA-568 Structured Cabling Standard
- ISO/IEC 14763-2 (administration of cabling infrastructure)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
