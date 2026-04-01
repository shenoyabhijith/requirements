# Requirement: REQ-TRN-IP-006

## Title

Address Function Segmentation by Network Layer

## Requirement Statement

The training addressing plan **SHALL** identify which addresses are used for routed underlay transport, which are used for overlay functions if present, and which are used for management or service access, covering 100% of allocated address blocks across all network segments.

## Rationale

A training fabric supporting 20,000 to 30,000 GPUs uses addresses across multiple network layers — underlay routing (loopbacks, P2P links), overlay functions (VTEP addresses, tenant subnets), and management or service access (out-of-band management, DNS, NTP, IPAM, automation endpoints). If these roles are not explicitly documented and separated, operators cannot apply targeted security policies, troubleshoot layer-specific failures, or plan capacity per function. Ambiguity in address-to-function mapping increases mean time to repair when collective operations stall due to connectivity issues in one layer being misdiagnosed as a problem in another.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Underlay address types documented | Loopback addresses, fabric P2P link addresses, and router-ID assignments |
| Overlay address types documented | VTEP source addresses, overlay tenant subnets, and anycast gateway addresses if overlay is deployed |
| Management address types documented | Out-of-band management interfaces, in-band service access (DNS, NTP, syslog, IPAM, automation endpoints) |
| Documentation coverage | 100% of allocated address blocks mapped to one of the three functional categories |

## Compliance Criteria

1. **Full Compliance:** Vendor provides an addressing plan that explicitly categorizes every allocated address block as underlay transport, overlay function, or management/service access; the plan documents address types within each category (e.g., loopbacks and P2P under underlay, VTEPs under overlay, OOB and service endpoints under management); 100% of allocated blocks are mapped to a functional category.
2. **Partial Compliance:** Vendor categorizes most address blocks by function but leaves some blocks unclassified, or does not distinguish between overlay and underlay addresses when an overlay is present.
3. **Non-Compliance:** Vendor provides an address plan without functional categorization, or address blocks are assigned without identifying their network-layer role.

## Dependencies

- REQ-TRN-IP-001

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- RFC 8365 — A Network Virtualization Overlay Solution Using EVPN
- `research/topics/ip-addressing-scale.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
