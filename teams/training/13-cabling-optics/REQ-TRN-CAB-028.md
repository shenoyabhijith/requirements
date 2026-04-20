# Requirement: REQ-TRN-CAB-028

## Title

Minimize Excessive Link Distance Variation Across Fabric Tiers

## Requirement Statement

The cabling design **SHALL** limit link distance variation within each fabric tier to no more than 20% of the median link length for that tier. No individual link within a tier **SHALL** exceed 150% of the median link length for that tier. Fiber routing paths **SHALL** be designed to equalize cable lengths across parallel links within the same tier.

## Rationale

Distributed training collective operations are sensitive to timing skew between parallel paths. Excessive variation in link distances introduces differential latency across paths in the same tier, which can desynchronize collective operations and reduce GPU utilization. Constraining distance variation ensures deterministic, balanced performance across all links within each tier of the training fabric.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum distance variation within a tier | 20% of median link length |
| Maximum individual link length relative to tier median | 150% of median |
| Distance equalization method | Structured fiber routing with controlled pathway lengths |
| Measurement granularity | Per-link OTDR or optical length verification |
| Applicable tiers | GPU-to-leaf, leaf-to-spine, spine-to-spine, inter-pod |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that all links within each tier are within 20% of the tier's median length, no link exceeds 150% of the median, and provides OTDR or equivalent measurements for verification.
2. **Partial Compliance:** Vendor meets the 20% variation target for at least three of four tiers, or individual outlier links are between 150% and 175% of the median.
3. **Non-Compliance:** Vendor's design results in distance variation exceeding 30% of the median within any tier, or individual links exceed 175% of the tier median.

## Dependencies

- REQ-TRN-CAB-021
- REQ-TRN-CAB-010

## References

- IEEE 802.3df (Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet)
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
