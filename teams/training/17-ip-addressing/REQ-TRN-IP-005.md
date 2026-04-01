# Requirement: REQ-TRN-IP-005

## Title

IPv6 Support for Fabric Underlay Links

## Requirement Statement

The network infrastructure **SHOULD** support IPv6 addressing on 100% of fabric underlay point-to-point links, including the use of IPv6 link-local addresses for BGP unnumbered peering to carry IPv4 network layer reachability information per RFC 8950.

## Rationale

BGP unnumbered peering using IPv6 link-local addresses eliminates the need to allocate, track, and manage thousands of /31 IPv4 prefixes across fabric point-to-point links, dramatically reducing IPAM complexity at 20,000 to 30,000 GPU scale. This approach simplifies switch provisioning templates, reduces configuration errors, and accelerates fabric deployment. Without BGP unnumbered support, operators must allocate and manage individual /31 subnets for every inter-switch link, creating a significant operational burden and a larger surface for addressing mistakes that can disrupt training traffic.

## Category

- **Domain:** IP Addressing
- **Priority:** Medium
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| IPv6 link-local coverage | 100% of fabric point-to-point links when BGP unnumbered is deployed |
| BGP unnumbered protocol support | IPv6 link-local next-hop for IPv4 NLRI per RFC 8950 |
| Interoperability | BGP unnumbered operation validated across at least two network operating system implementations |
| IPv4 NLRI transport | Full IPv4 reachability maintained over IPv6 link-local peering sessions |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates BGP unnumbered peering using IPv6 link-local addresses on all fabric P2P links; IPv4 routes are carried with IPv6 next-hops per RFC 8950; interoperability is validated across at least two network operating system implementations in the proposed solution.
2. **Partial Compliance:** Vendor supports BGP unnumbered on a subset of fabric links, or supports it only within a single network operating system implementation without cross-platform validation.
3. **Non-Compliance:** Vendor does not support BGP unnumbered or IPv6 link-local peering on fabric underlay links.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-003

## References

- RFC 8950 — Advertising IPv4 Network Layer Reachability Information (NLRI) with an IPv6 Next Hop
- RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification
- RFC 6164 — Using 127-Bit IPv6 Prefixes on Inter-Router Links
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
