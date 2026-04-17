# Requirement: REQ-TRN-SF-005

## Title

Minimum Per-Port Line Rate for Training Switching Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum per-port line rate of 400 Gbps on all data-plane ports, with the architecture designed to support 800 Gbps per port as the target configuration.

## Rationale

Per-port line rate must match or exceed per-GPU NIC bandwidth to prevent the switching fabric from becoming a bottleneck for training collective operations. With each GPU requiring 400-800 Gbps of dedicated backend bandwidth for all-reduce and all-gather operations, switch ports operating below the NIC rate introduce oversubscription at the first hop, directly reducing collective throughput. The 800 Gbps target aligns with next-generation NIC capabilities and the bandwidth demands of frontier model training at 20,000 GPU scale.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-port line rate | 400 Gbps |
| Target per-port line rate | 800 Gbps |
| Signaling | PAM4 (4-level pulse amplitude modulation) |
| SerDes lane rate (400G) | 4 x 106.25 Gbps |
| SerDes lane rate (800G) | 8 x 106.25 Gbps or 4 x 212.5 Gbps |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates all fabric data-plane ports operating at 400 Gbps or above with sustained line-rate forwarding during all-reduce traffic patterns, and provides a documented path to 800 Gbps per port.
2. **Partial Compliance:** All ports operate at 400 Gbps line rate but the vendor cannot demonstrate a path to 800 Gbps, or 800 Gbps is supported but not on all port configurations.
3. **Non-Compliance:** Any fabric data-plane port operates below 400 Gbps line rate.

## Dependencies

- REQ-TRN-SF-001

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
