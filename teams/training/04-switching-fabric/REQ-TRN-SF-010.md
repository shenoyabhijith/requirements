# Requirement: REQ-TRN-SF-010

## Title

Next-Generation Fabric Readiness for 1.6 Tbps Per-Port Operation

## Requirement Statement

The switching fabric design **SHOULD** accommodate an upgrade path to 1.6 Tbps per-port operation in alignment with the IEEE 802.3dj standard timeline, without requiring a full fabric redesign.

## Rationale

The transition from 800 Gbps to 1.6 Tbps per port is expected by 2026-2027, driven by next-generation switching ASICs at 102.4 Tbps aggregate capacity. For a 20,000 GPU training cluster with a multi-year operational lifecycle, designing the fabric to accommodate 1.6 Tbps ports enables doubling per-GPU bandwidth or halving spine switch count without replacing the entire fabric. This forward compatibility protects the infrastructure investment and supports growing training workload bandwidth demands as model sizes continue to increase.

## Category

- **Domain:** Switching Fabric
- **Priority:** Medium
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Target per-port line rate | 1.6 Tbps |
| Target switch aggregate capacity | 102.4 Tbps (64 x 1.6T or 128 x 800G) |
| Standard alignment | IEEE 802.3dj |
| SerDes lane rate | 8 x 212.5 Gbps (224G SerDes, PAM4) |
| Upgrade path | In-place port upgrade or switch replacement without fabric redesign |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a fabric design that can accommodate 1.6 Tbps per-port switches through in-place upgrade or switch-for-switch replacement without changing the cabling plant or fabric topology, with a documented timeline for 1.6 Tbps switch availability.
2. **Partial Compliance:** Vendor provides a roadmap for 1.6 Tbps support but the upgrade requires partial cabling or topology changes, or the timeline extends beyond 2027.
3. **Non-Compliance:** Fabric design has no accommodation for 1.6 Tbps per-port operation, or an upgrade to 1.6 Tbps would require a full fabric redesign.

## Dependencies

- REQ-TRN-SF-005
- REQ-TRN-SF-007

## References

- IEEE 802.3dj (1.6 Tbps Ethernet, expected 2026)
- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
