# Requirement: REQ-TRN-RT-002

## Title

Equal-Cost Multipath Forwarding Across All Spine Paths

## Requirement Statement

The training fabric underlay **SHALL** support equal-cost multipath (ECMP) forwarding across a minimum of 64 parallel paths equal to the number of spine switches in the fabric tier, with 100% of leaf-to-spine uplinks participating.

## Rationale

Distributed training collective operations such as all-reduce and all-gather generate large, long-lived flows with low packet-header entropy. If the underlay cannot forward across all available equal-cost paths, hash collisions concentrate traffic on a subset of spine links, creating hotspots that increase tail latency and reduce GPU utilization. At 30,000-GPU scale, even modest path underutilization compounds into measurable degradation of job completion time.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum ECMP path count | Equal to the number of spine switches in the fabric tier |
| ECMP scope | All leaf-to-spine uplinks participating in the routed underlay |
| Path selection determinism | Consistent forwarding for a given flow across topology changes only when paths are added or removed |
| Hardware support | ECMP path resolution performed in the forwarding ASIC, not in software |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates ECMP forwarding across a number of parallel paths equal to the spine count, with hardware-based path resolution and consistent flow-to-path mapping under steady-state conditions.
2. **Partial Compliance:** Vendor supports ECMP but with a maximum path count lower than the spine count, or relies on software-based path resolution for some portion of traffic.
3. **Non-Compliance:** Vendor does not support ECMP, or artificially limits the number of equal-cost paths below the spine count with no available workaround.

## Dependencies

- REQ-TRN-RT-001

## References

- IETF RFC 7938 — Use of BGP in Large-Scale Data Centers
- IETF RFC 2992 — Analysis of an Equal-Cost Multi-Path Algorithm
- `research/topics/bgp-fabric-routing.md`
- `research/topics/adaptive-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
