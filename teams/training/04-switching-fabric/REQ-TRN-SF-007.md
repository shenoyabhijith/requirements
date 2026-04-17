# Requirement: REQ-TRN-SF-007

## Title

Spine Switch Radix and Aggregate Capacity for Training Fabric

## Requirement Statement

The switching fabric **SHALL** deploy spine switches with a minimum radix of 64 ports at 800 Gbps each, providing at least 51.2 Tbps of aggregate switching capacity per spine switch, with the design accommodating next-generation switches at 102.4 Tbps.

## Rationale

Switch radix determines fabric tier count, path diversity, and maximum endpoint scale. At 20,000 GPU scale with 8 NICs per compute node, the fabric must support 160,000 backend endpoints. A 64-port 800G spine switch (51.2 Tbps) enables a three-tier Clos that scales to this endpoint count with adequate ECMP path diversity. Designing for 102.4 Tbps next-generation switches (128 x 800G or 64 x 1.6T) provides a path to reduce tier count or increase scale without a fabric redesign, supporting training workload growth.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spine switch radix | 64 ports |
| Minimum per-port speed (spine) | 800 Gbps |
| Minimum aggregate switching capacity | 51.2 Tbps per spine switch |
| Next-generation target capacity | 102.4 Tbps (128 x 800 Gbps or 64 x 1.6 Tbps) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates spine switches with at least 64 ports at 800 Gbps each, providing 51.2 Tbps or greater aggregate capacity with all ports forwarding at line rate, and a documented plan for 102.4 Tbps spine switches.
2. **Partial Compliance:** Spine switches provide 51.2 Tbps aggregate but with fewer than 64 ports, or provide 64 ports at 400 Gbps (25.6 Tbps) with a documented upgrade path to 800 Gbps per port.
3. **Non-Compliance:** Spine switch aggregate capacity falls below 25.6 Tbps, or radix is insufficient to support the required three-tier Clos at 20,000 GPU scale.

## Dependencies

- REQ-TRN-SF-001
- REQ-TRN-SF-005

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- IEEE 802.3dj (1.6 Tbps Ethernet, expected 2026)
- `research/topics/switching-fabric-performance.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
