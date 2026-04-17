# Requirement: REQ-TRN-RT-004

## Title

IPv4 RoCEv2 Forwarding with IPv6 Link-Local BGP Peering

## Requirement Statement

The training fabric underlay **SHALL** forward RoCEv2 traffic over IPv4 and use IPv6 link-local addresses for BGP peering on 100% of fabric inter-switch links in accordance with RFC 8950.

## Rationale

At 30,000-GPU scale, allocating unique /31 IPv4 subnets to every point-to-point fabric link creates thousands of address assignments that must be planned, provisioned, and maintained. IPv6 link-local peering eliminates this operational burden by using auto-generated addresses on every fabric link while carrying IPv4 network layer reachability information for RoCEv2 transport. This approach simplifies IP address management, reduces provisioning errors, and positions the fabric for future IPv6 migration without disrupting the proven IPv4-based RoCEv2 data plane.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RoCEv2 transport network layer | IPv4 |
| BGP peering address type | IPv6 link-local on all fabric point-to-point links |
| IPv4 NLRI advertisement | Carried over IPv6 link-local BGP sessions per RFC 8950 |
| Fabric link address allocation | No /31 IPv4 subnets required on fabric inter-switch links |
| Cross-vendor interoperability | IPv6 link-local peering with RFC 8950 next-hop handling validated across at least two network operating system implementations |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates BGP peering over IPv6 link-local addresses on all fabric inter-switch links, advertising IPv4 NLRI per RFC 8950, with RoCEv2 traffic forwarded over IPv4. Cross-vendor interoperability of link-local peering is validated.
2. **Partial Compliance:** Vendor supports IPv6 link-local BGP peering but requires /31 IPv4 addresses on some fabric links, or has not validated cross-vendor interoperability of RFC 8950 next-hop handling.
3. **Non-Compliance:** Vendor requires IPv4 addresses on all fabric inter-switch links for BGP peering, or does not support RFC 8950.

## Dependencies

- REQ-TRN-RT-001

## References

- IETF RFC 8950 (Advertising IPv4 Network Layer Reachability Information (NLRI) with an IPv6 Next Hop)
- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- IETF RFC 2545 (Use of BGP-4 Multiprotocol Extensions for IPv6 Inter-Domain Routing)
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
