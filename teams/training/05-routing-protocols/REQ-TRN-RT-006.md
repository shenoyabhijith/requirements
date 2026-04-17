# Requirement: REQ-TRN-RT-006

## Title

Leaf Switch Route Table Scale Capacity

## Requirement Statement

Each leaf switch in the training fabric **SHALL** support a forwarding information base (FIB) capacity of at least 128,000 IPv4 routes and 64,000 IPv6 routes with full ECMP path resolution maintained for 100% of prefixes.

## Rationale

At 30,000-GPU scale with per-device ASN assignment and potential growth to 60,000 nodes, each leaf switch must store host routes for all GPU compute nodes plus infrastructure prefixes with headroom for growth. If the FIB overflows, the switch falls back to software forwarding or silently drops ECMP paths, causing traffic blackholes or asymmetric loading that stalls collective operations. This failure mode produces no alarms in most implementations, making it critical to specify capacity requirements explicitly.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum IPv4 FIB capacity | 128,000 routes |
| Minimum IPv6 FIB capacity | 64,000 routes |
| ECMP resolution | Full ECMP path set maintained for all prefixes at maximum FIB utilization |
| FIB overflow behavior | Switch SHALL generate an alarm when FIB utilization exceeds 80% of capacity |
| Hardware forwarding | All routes resolved in the forwarding ASIC, not in software |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates leaf switch FIB capacity of at least 128,000 IPv4 and 64,000 IPv6 routes with full ECMP resolution at maximum utilization, hardware-based forwarding for all routes, and configurable FIB utilization alarms at 80% threshold.
2. **Partial Compliance:** Vendor meets the FIB capacity requirement but cannot maintain full ECMP resolution at maximum utilization, or does not support FIB utilization alarms.
3. **Non-Compliance:** Vendor leaf switch FIB capacity is below the required minimums, or routes fall back to software forwarding when the hardware FIB is exhausted.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-002
- REQ-TRN-RT-005

## References

- IETF RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
