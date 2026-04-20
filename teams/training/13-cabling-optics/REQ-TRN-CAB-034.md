# Requirement: REQ-TRN-CAB-034

## Title

Rapid Identification and Isolation of Optic, Patching, and Cabling Faults

## Requirement Statement

The cabling infrastructure **SHALL** support fault identification and isolation to a specific fiber strand, patch connection, or transceiver within 15 minutes of fault detection. The design **SHALL** include visual trace capability (visible fault locator access at each patch panel), optical power monitoring on all active transceivers, and structured labeling per TIA-606 that maps each physical port to its logical interface and topology position.

## Rationale

In a training fabric with thousands of optical links, a single failed strand, dirty connector, or degraded transceiver can cause link errors that degrade collective operation performance. Rapid fault isolation minimizes the duration of degraded bandwidth, reduces the blast radius of troubleshooting activities, and restores full fabric capacity before training job performance is materially affected.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum fault isolation time | 15 minutes from detection to strand-level identification |
| Visual fault locator access | Available at every patch panel |
| Optical power monitoring | All active transceivers with threshold alarming |
| Labeling standard | TIA-606 with port-to-logical-interface mapping |
| Fault isolation granularity | Individual fiber strand, patch connection, or transceiver |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates fault isolation to strand level within 15 minutes, provides visual fault locator access at all patch panels, supports optical power monitoring with threshold alarms on all transceivers, and labels per TIA-606 with logical mapping.
2. **Partial Compliance:** Vendor achieves fault isolation within 15-30 minutes, or visual fault locator access is available at 80% or more of patch panels, or optical power monitoring covers at least 90% of transceivers.
3. **Non-Compliance:** Vendor cannot isolate faults within 30 minutes, lacks visual fault locator access, or does not provide optical power monitoring on active transceivers.

## Dependencies

- REQ-TRN-CAB-015
- REQ-TRN-CAB-020

## References

- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure
- IEEE 802.3df (Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
