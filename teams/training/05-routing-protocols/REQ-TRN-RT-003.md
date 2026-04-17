# Requirement: REQ-TRN-RT-003

## Title

Multipath Forwarding Preservation During Single Link Failure

## Requirement Statement

The training fabric underlay **SHALL** support BGP Prefix-Independent Convergence (PIC) and maintain equal-cost multipath forwarding across all remaining paths within 50 milliseconds of a single link failure, independent of the number of prefixes in the routing table.

## Rationale

Training jobs execute collective operations continuously across thousands of GPUs for hours or days. A single link failure that disrupts forwarding paths causes packet loss or congestion on surviving links, stalling collective operations and increasing job completion time. Prefix-independent convergence ensures that failover speed does not degrade as the routing table grows with fabric scale. Without sub-50 ms local failover, RoCEv2 connections may time out and trigger costly RDMA reconnection cycles that compound across the entire training job.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Local PIC failover time | 50 milliseconds or less after single link failure or next-hop unreachable detection |
| Remote PIC failover time | 500 milliseconds or less for prefixes whose backup next-hop must be learned via BGP update propagation |
| ECMP path reduction | At most one path removed (the failed link) |
| Convergence scaling | Independent of prefix count in the routing table |
| Backup path pre-computation | Platform shall maintain pre-computed backup paths for all ECMP and non-ECMP prefixes |
| Failure detection mechanism | BFD or equivalent hardware-offloaded detection with intervals of 50 milliseconds and a detection multiplier of 3 (150 ms detection time); PIC failover triggered by BFD session-down events without waiting for BGP hold-timer expiry |
| Traffic loss during failover | No sustained packet loss beyond the detection interval |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that upon a single link failure, ECMP forwarding reconverges to all remaining paths within 50 milliseconds, with convergence time independent of prefix count, using hardware-offloaded failure detection.
2. **Partial Compliance:** Vendor achieves reconvergence within 500 milliseconds, or convergence time scales with prefix count but remains under 50 milliseconds at the required fabric scale.
3. **Non-Compliance:** Vendor cannot demonstrate sub-500 millisecond reconvergence, or convergence time grows proportionally with prefix count, or ECMP paths are not preserved after a single link failure.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-002

## References

- IETF RFC 7938 — Use of BGP in Large-Scale Data Centers
- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- IETF RFC 5881 — Bidirectional Forwarding Detection for IPv4 and IPv6 (Single Hop)
- draft-ietf-rtgwg-bgp-pic-23 — BGP Prefix Independent Convergence
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
