# Requirement: REQ-INF-SL-014

## Title

Future Per-Rack Bandwidth Density Growth from 400G to 800G and Beyond

## Requirement Statement

The inference spine-leaf architecture **SHALL** support future increases in per-rack bandwidth density as hardware generations evolve from 400G to 800G and beyond, without requiring replacement of the spine-tier switching infrastructure.

## Rationale

Network interface speeds are progressing from 400 Gbps to 800 Gbps (IEEE 802.3df) and toward 1.6 Tbps (IEEE 802.3dj). As next-generation GPU compute nodes ship with higher-speed network interfaces, the fabric must accommodate increased per-rack bandwidth without a spine-tier forklift upgrade. Designing spine switches with optic-agnostic port capacity and sufficient aggregate bandwidth headroom protects the initial capital investment and extends the useful life of the infrastructure.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Current per-port speed | 400 Gbps |
| Target per-port speed | 800 Gbps (minimum), with pathway to 1.6 Tbps |
| Spine switch port flexibility | Ports capable of operating at 400G and 800G via optic change only |
| Aggregate spine bandwidth headroom | Minimum 50% headroom above initial 400G deployment bandwidth |
| Leaf-to-spine uplink migration | Upgradable from 400G to 800G without spine switch replacement |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates spine switches with ports supporting both 400G and 800G operation via transceiver change, with at least 50% aggregate bandwidth headroom above the initial 400G deployment, and a documented migration path to 800G and 1.6T.
2. **Partial Compliance:** Vendor supports 400G to 800G migration on spine switches but with less than 50% bandwidth headroom, or migration requires partial spine reconfiguration.
3. **Non-Compliance:** Spine switches cannot support 800G ports, or migration to higher speeds requires full spine-tier replacement.

## Dependencies

- REQ-INF-SL-002
- REQ-INF-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- IEEE 802.3dj (1.6 Terabit Ethernet, expected July 2026)
- `research/topics/800g-optics-cabling.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
