# Requirement: REQ-TRN-RT-010

## Title

Remote Node Failover Convergence

## Requirement Statement

The training fabric underlay **SHALL** restore full equal-cost multipath forwarding to all reachable destinations within 500 milliseconds of a single leaf or spine switch failure.

## Rationale

A switch failure is more disruptive than a single link failure because every prefix advertised by that device must be withdrawn and reconverged simultaneously. At 30,000-GPU scale, a failed leaf switch takes an entire rack of GPU compute nodes offline, and a failed spine removes a forwarding path from every leaf in the fabric. If reconvergence exceeds 500 milliseconds, RoCEv2 transport timers expire, RDMA connections reset, and in-progress collective operations stall across all GPUs participating in the affected training job. Sub-500 ms remote failover ensures the blast radius is limited to the lost node itself, not the surrounding fabric.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Remote failover time | 500 milliseconds or less after single switch failure |
| Failure scope | Single leaf switch or single spine switch |
| ECMP restoration | All remaining equal-cost paths active and forwarding after convergence |
| Convergence scaling | Independent of prefix count on the failed device |
| Detection mechanism | BFD or equivalent hardware-offloaded detection per REQ-TRN-RT-007 |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that upon a single leaf or spine switch failure, ECMP forwarding to all reachable destinations reconverges within 500 milliseconds, with convergence time independent of the number of prefixes withdrawn, using hardware-offloaded failure detection.
2. **Partial Compliance:** Vendor achieves reconvergence within 1 second, or convergence time scales with prefix count but remains under 500 milliseconds at the required fabric scale.
3. **Non-Compliance:** Vendor cannot demonstrate sub-1 second reconvergence after a switch failure, or ECMP paths are not fully restored after convergence completes.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-002
- REQ-TRN-RT-003
- REQ-TRN-RT-007

## References

- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- IETF RFC 5880 (Bidirectional Forwarding Detection (BFD))
- draft-ietf-rtgwg-bgp-pic-23 (BGP Prefix Independent Convergence)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
