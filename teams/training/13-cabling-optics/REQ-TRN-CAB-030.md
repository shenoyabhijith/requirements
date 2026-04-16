# Requirement: REQ-TRN-CAB-030

## Title

Structured Patching to Reduce Mispatching, Polarity Errors, and Operational Delay

## Requirement Statement

The cabling infrastructure **SHALL** use structured patch fields with a documented patching schema that enforces polarity consistency per TIA-568 Type-A, Type-B, or Type-C polarity methods. All patch panels **SHALL** be labeled per TIA-606 with unique identifiers for every port, and the patch field layout **SHALL** enable a trained technician to complete a single patch operation in 5 minutes or less including verification.

## Rationale

At the scale of a 20,000-GPU training fabric, thousands of patch connections exist across multiple distribution areas. Mispatching or polarity errors cause link failures that are difficult to diagnose and directly disrupt training jobs. A structured, labeled patching system reduces human error, accelerates fault resolution, and ensures that maintenance operations do not introduce new faults into the live fabric.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Polarity method | TIA-568 Type-A, Type-B, or Type-C (consistent throughout) |
| Labeling standard | TIA-606 with unique per-port identifiers |
| Maximum single patch operation time | 5 minutes including verification |
| Patch panel density | Minimum 144 fibers per 1U panel |
| Polarity verification | 100% of connections tested at installation |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a structured patching design with consistent polarity method, TIA-606-compliant labeling on all ports, demonstrated patch operation time of 5 minutes or less, and 100% polarity verification at installation.
2. **Partial Compliance:** Vendor meets labeling and polarity requirements but patch operation time averages between 5 and 10 minutes, or polarity verification covers at least 90% of connections.
3. **Non-Compliance:** Vendor does not enforce a consistent polarity method, labeling does not follow TIA-606, or patch operation time exceeds 10 minutes.

## Dependencies

- REQ-TRN-CAB-034
- REQ-TRN-CAB-035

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
