# Requirement: REQ-TRN-CAB-022

## Title

Dense Multi-Tier Connectivity for Leaf-Spine, GPU-to-Leaf, Storage-to-Fabric, and Inter-Pod Links

## Requirement Statement

The cabling plant **SHALL** provide dedicated optical connectivity for each of the following tiers: GPU compute node to leaf switch, leaf switch to spine switch, storage nodes to fabric switches, and inter-pod backbone links, with each tier supporting a minimum port density of 64 optical ports per switch and a minimum aggregate capacity of 25.6 Tbps per switch chassis.

## Rationale

Training fabrics require dense, structured connectivity across multiple network tiers to support the traffic patterns of large-scale distributed training. Insufficient port density or aggregate bandwidth at any single tier creates a choke point that limits collective operation throughput and increases job completion time. Defining per-tier density and capacity thresholds ensures the physical plant matches the logical topology requirements.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum optical ports per switch | 64 ports |
| Minimum aggregate capacity per switch | 25.6 Tbps |
| Required connectivity tiers | GPU-to-leaf, leaf-to-spine, storage-to-fabric, inter-pod |
| Fiber type per tier | Single-mode for inter-pod; multimode or single-mode for intra-pod |
| Connector density per patch panel | Minimum 144 fibers per 1U panel |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a cabling design that delivers dedicated optical paths for all four tiers, meets or exceeds 64 ports per switch and 25.6 Tbps aggregate capacity, and uses patch panels with at least 144-fiber density per 1U.
2. **Partial Compliance:** Vendor meets density requirements for three of four tiers, or aggregate capacity falls between 20 Tbps and 25.6 Tbps per switch.
3. **Non-Compliance:** Vendor does not differentiate cabling by tier, or port density falls below 48 ports per switch, or aggregate capacity is below 20 Tbps.

## Dependencies

- REQ-TRN-CAB-021
- REQ-TRN-CAB-027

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
