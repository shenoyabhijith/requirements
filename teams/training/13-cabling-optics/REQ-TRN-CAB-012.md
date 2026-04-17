# Requirement: REQ-TRN-CAB-012

## Title

Minimize Unnecessary Patch Points, Cross-Connect Complexity, and Excessive Cable Lengths

## Requirement Statement

The structured cabling design **SHALL** limit optical patch points to a maximum of three per end-to-end link (inclusive of both termination endpoints), **SHALL NOT** introduce cross-connects that are not required by the logical network architecture, and **SHALL** ensure that cable lengths do not exceed 110% of the shortest feasible route between endpoints.

## Rationale

Each additional patch point introduces insertion loss, increases potential failure points, and adds to the maintenance burden. Excessive cable lengths consume pathway capacity and degrade signal quality through unnecessary attenuation. Minimizing these factors keeps the optical link budget within specified margins, reduces troubleshooting complexity, and supports the high-bandwidth, low-latency links required by GPU collective operations during training.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum patch points per end-to-end link | 3 (including both termination endpoints) |
| Maximum cable length overhead | 110% of shortest feasible route |
| Cross-connect justification | Each cross-connect must be justified by logical architecture requirements |
| Maximum insertion loss per patch point | 0.5 dB per mated pair (per TIA-568) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor's design limits patch points to three or fewer per link, documents justification for each cross-connect, cable lengths are within 110% of the shortest route, and insertion loss per patch point is within TIA-568 limits.
2. **Partial Compliance:** Vendor meets patch point limits on backbone links but exceeds three patch points on some horizontal links, or cable lengths exceed 110% but remain within 125% of the shortest route.
3. **Non-Compliance:** Vendor's design includes more than three patch points per link without justification, introduces unnecessary cross-connects, or cable lengths routinely exceed 125% of the shortest feasible route.

## Dependencies

- REQ-TRN-CAB-010
- REQ-TRN-CAB-011

## References

- TIA-568 Structured Cabling Standard
- IEEE 802.3df (optical link budget specifications)
- IEC 61300 Series (fiber optic interconnecting devices)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
