# Requirement: REQ-TRN-CAB-011

## Title

Standardized Optic Types, Connectors, Patching, and Fiber Classes

## Requirement Statement

The optical infrastructure **SHALL** use no more than three standardized transceiver form factors across the entire facility, **SHALL** standardize on LC or MPO/MTP connector types for all structured cabling, and **SHALL** specify fiber classes (OS2 single-mode and OM4 or OM5 multimode) appropriate to reach requirements, ensuring uniform sparing and interoperability.

## Rationale

Excessive variety in optic types, connector styles, and fiber classes increases spare inventory costs, complicates troubleshooting, and raises the risk of incompatible connections. Standardizing on a minimal set of transceiver form factors and connector types simplifies procurement, reduces mean time to repair, and ensures that any trained operator can service any link in the facility, which is critical for maintaining GPU availability during large-scale training runs.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum transceiver form factors | 3 across the facility |
| Connector types | LC duplex and MPO/MTP (8-fiber or 16-fiber) |
| Single-mode fiber class | OS2 per IEC 60793-2-50 |
| Multimode fiber class | OM4 (minimum) or OM5 per IEC 60793-2-10 |
| Polarity management | TIA-568 Method B or universal polarity system |
| Connector endface quality | IEC 61300-3-35 pass criteria |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor uses three or fewer transceiver form factors, standardizes on LC and MPO/MTP connectors, specifies OS2 and OM4/OM5 fiber classes matched to reach, implements a documented polarity management scheme, and meets IEC 61300-3-35 endface quality criteria.
2. **Partial Compliance:** Vendor meets most standardization requirements but uses four transceiver form factors, or does not document a polarity management scheme.
3. **Non-Compliance:** Vendor uses more than four transceiver form factors, mixes incompatible connector types, or does not specify fiber classes aligned with reach requirements.

## Dependencies

- REQ-TRN-CAB-010
- REQ-TRN-CAB-012

## References

- TIA-568 Structured Cabling Standard
- IEEE 802.3df (800 Gbps Ethernet physical layer specifications)
- IEC 60793-2-50 (single-mode fiber specifications)
- IEC 60793-2-10 (multimode fiber specifications)
- IEC 61300-3-35 (fiber optic connector endface quality)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
