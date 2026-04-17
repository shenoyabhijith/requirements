# Requirement: REQ-TRN-IP-008

## Title

Address Family Policy and IPv6 Fabric Support

## Requirement Statement

The network addressing plan **SHALL** classify 100% of network segments as IPv4-only, IPv6-only, or dual-stack, support dual-stack operation on all segments where both address families are required, and support IPv6 link-local addressing on 100% of fabric underlay point-to-point links for BGP unnumbered peering per RFC 8950.

## Rationale

A 20,000 to 30,000 GPU training fabric uses a mix of protocols and services with varying IPv4 and IPv6 requirements — BGP unnumbered relies on IPv6 link-local, while many storage and management services still require IPv4 reachability. Without a clear per-segment dual-stack policy, operators risk deploying services on segments that lack the required address family, causing reachability failures that stall training jobs or block management access. BGP unnumbered with IPv6 link-local eliminates thousands of /31 IPv4 allocations on fabric links, dramatically reducing IPAM complexity. An explicit address family policy ensures that automation templates, firewall rules, and monitoring are configured correctly on each segment.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Segment classification | Every network segment classified as IPv4-only, IPv6-only, or dual-stack |
| Dual-stack segments | Both address families fully operational with independent forwarding |
| Documentation coverage | 100% of network segments have an explicit address family designation |
| Fabric underlay IPv6 | 100% of fabric P2P links support IPv6 link-local for BGP unnumbered peering |
| BGP unnumbered protocol | IPv6 link-local next-hop for IPv4 NLRI per RFC 8950 |
| Interoperability | BGP unnumbered validated across at least two network operating system implementations |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a documented per-segment address family policy covering all network segments (backend, storage, management, external, fabric underlay); dual-stack segments demonstrate independent forwarding for both IPv4 and IPv6; all fabric underlay links support BGP unnumbered with IPv6 link-local peering per RFC 8950; interoperability is validated across at least two network operating system implementations.
2. **Partial Compliance:** Vendor supports dual-stack on most segments but does not document the address family policy for all segments, or BGP unnumbered is supported on a subset of fabric links or within a single NOS implementation only.
3. **Non-Compliance:** Vendor does not define a per-segment address family policy, the infrastructure cannot support dual-stack where required, or IPv6 link-local peering is not supported on fabric underlay links.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-003

## References

- RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification
- RFC 8950 — Advertising IPv4 NLRI with an IPv6 Next Hop
- RFC 6164 — Using 127-Bit IPv6 Prefixes on Inter-Router Links
- RFC 4213 — Basic Transition Mechanisms for IPv6 Hosts and Routers
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-02*
*Status: Draft*
