# Requirement: REQ-TRN-SL-016

## Title

Spine and Leaf Placement to Minimize Cable Distance and Latency Variation

## Requirement Statement

Spine and leaf switch placement **SHALL** minimize cable distance between tiers and reduce latency variation to no more than 500 nanoseconds between the shortest and longest leaf-to-spine paths, while ensuring adequate physical access for maintenance operations.

## Rationale

In a Clos fabric, ECMP distributes traffic across all available spine paths. If cable lengths vary significantly between leaf-to-spine connections, latency variation across ECMP paths increases, which causes packet reordering and degrades the performance of RDMA-based collective operations. Limiting latency variation to 500 nanoseconds ensures that all ECMP paths deliver near-identical forwarding delay, preserving in-order delivery and maximizing GPU utilization during training.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum latency variation (leaf-to-spine) | 500 nanoseconds between shortest and longest paths |
| Cable length equalization | All leaf-to-spine cables within a pod within 10 meters of each other |
| Spine placement | Centralized within the facility to minimize maximum cable run |
| Maintenance clearance | Minimum 1200 mm front and rear access to all spine and leaf positions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates spine and leaf placement with measured or calculated latency variation of 500 nanoseconds or less between shortest and longest leaf-to-spine paths, with cable length documentation and maintenance clearance verification.
2. **Partial Compliance:** Latency variation is between 500 nanoseconds and 1 microsecond with documented justification and analysis of impact on ECMP path selection and packet reordering.
3. **Non-Compliance:** Latency variation exceeds 1 microsecond between leaf-to-spine paths, or vendor does not provide cable length or latency variation analysis.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-SL-004

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet (fiber reach specifications))
- TIA-568 (Commercial Building Telecommunications Cabling Standard)
- `research/topics/800g-optics-cabling.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
