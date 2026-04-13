# Requirement: REQ-TRN-RT-013

## Title

BGP Prefix-Independent Convergence

## Requirement Statement

The routing platform **SHALL** support BGP Prefix-Independent Convergence (PIC) achieving sub-50 millisecond failover for all prefixes when a next-hop becomes unreachable.

## Rationale

In a large-scale Clos fabric serving 20,000 GPUs, a single next-hop failure can affect thousands of prefixes simultaneously. Without PIC, the routing platform must individually update each prefix in the forwarding table, resulting in convergence times of 10 to 200 seconds that scale linearly with prefix count. During this window, GPU collective operations stall across the fabric, wasting compute time and potentially causing training job failures. PIC pre-computes backup next-hops so that when BFD detects a failure, the forwarding plane switches all affected prefixes to the pre-computed backup in a single operation, independent of the number of prefixes involved. This keeps failover within the sub-200 millisecond total recovery target required for lossless RDMA fabrics.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Local PIC failover time | Less than 50 milliseconds from next-hop unreachable detection to forwarding update for all affected prefixes |
| Remote PIC failover time | Less than 500 milliseconds for prefixes whose backup next-hop must be learned via BGP update propagation |
| Prefix scale independence | Failover time shall not increase as the number of affected prefixes grows, up to the full fabric prefix count |
| Backup path pre-computation | Platform shall maintain pre-computed backup paths for all ECMP and non-ECMP prefixes |
| Interaction with BFD | PIC failover shall be triggered by BFD session-down events without waiting for BGP hold-timer expiry |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates BGP PIC with sub-50 ms local failover for all affected prefixes when a next-hop becomes unreachable, with failover time independent of prefix count. Backup paths are pre-computed and PIC is triggered by BFD session-down events.
2. **Partial Compliance:** Vendor supports PIC but local failover exceeds 50 ms while remaining below 200 ms, or PIC is supported only for IPv4 prefixes and not IPv6, or backup path pre-computation is limited to ECMP prefixes only.
3. **Non-Compliance:** Vendor does not support Prefix-Independent Convergence, or failover time scales linearly with the number of affected prefixes.

## Dependencies

- REQ-TRN-RT-007

## References

- IETF draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- IETF RFC 7911 — Advertisement of Multiple Paths in BGP (Add-Paths)
- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
