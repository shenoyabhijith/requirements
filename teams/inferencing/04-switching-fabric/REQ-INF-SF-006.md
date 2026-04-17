# Requirement: REQ-INF-SF-006

## Title

Minimum Per-Port Line Rate for Inferencing Switching Fabric

## Requirement Statement

The switching fabric **SHALL** provide a minimum per-port line rate of 400 Gbps on all data-plane ports, with the architecture designed to support 800 Gbps per port as the target configuration.

## Rationale

Per-port line rate must match or exceed per-GPU NIC bandwidth to prevent the switching layer from becoming a bottleneck for inter-node inferencing traffic. With each GPU requiring 400 Gbps of dedicated backend bandwidth and a 1:1 NIC-to-GPU ratio, switch ports operating below 400 Gbps would create oversubscription at the first hop. The 800 Gbps target aligns with next-generation NIC and switch ASIC roadmaps and ensures the fabric can support growing model sizes and higher per-GPU bandwidth demands.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Inferencing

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

1. **Full Compliance:** Vendor demonstrates all fabric data-plane ports operating at 400 Gbps or above line rate with sustained forwarding at line rate, and provides a documented path to 800 Gbps per port.
2. **Partial Compliance:** All ports operate at 400 Gbps line rate but the vendor cannot demonstrate a path to 800 Gbps within the platform lifecycle.
3. **Non-Compliance:** Any fabric data-plane port operates below 400 Gbps line rate.

## Dependencies

- REQ-INF-SF-001

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
