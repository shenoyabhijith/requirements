# Requirement: REQ-INF-SF-007

## Title

Spine Switch Radix and Aggregate Capacity for Inferencing Fabric

## Requirement Statement

The switching fabric **SHALL** deploy spine switches with a minimum radix of 64 ports at 800 Gbps each, providing at least 51.2 Tbps of aggregate switching capacity per spine switch.

## Rationale

Switch radix directly determines fabric sizing and the number of endpoints reachable within a given tier count. At 20,000 GPU scale, a three-tier Clos fabric may be required depending on switch radix and pod sizing. A 64-port 800G spine switch (51.2 Tbps) supports the path diversity and bisection bandwidth needed for large-scale inferencing while minimizing the number of fabric tiers. Current-generation switching ASICs deliver 51.2 Tbps; designing for this capacity ensures the fabric can scale to full deployment without requiring additional tiers or excessive spine switch count.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spine switch radix | 64 ports |
| Minimum per-port speed (spine) | 800 Gbps |
| Minimum aggregate switching capacity | 51.2 Tbps per spine switch |
| Next-generation target | 102.4 Tbps (64 x 1.6 Tbps or 128 x 800 Gbps) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates spine switches with at least 64 ports at 800 Gbps each, providing 51.2 Tbps or greater aggregate switching capacity, with all ports forwarding at line rate simultaneously.
2. **Partial Compliance:** Spine switches provide 51.2 Tbps aggregate capacity but with fewer than 64 ports at higher speeds, or provide 64 ports at 400 Gbps (25.6 Tbps) with a documented upgrade path to 800 Gbps per port.
3. **Non-Compliance:** Spine switch aggregate capacity falls below 25.6 Tbps, or radix is insufficient to support the required fabric topology at 20,000 GPU scale.

## Dependencies

- REQ-INF-SF-001
- REQ-INF-SF-006

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- IEEE 802.3dj (1.6 Tbps Ethernet, expected 2026)
- `research/topics/switching-fabric-performance.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
