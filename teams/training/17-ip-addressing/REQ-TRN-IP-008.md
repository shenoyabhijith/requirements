# Requirement: REQ-TRN-IP-008

## Title

Dual-Stack Support Policy

## Requirement Statement

The network addressing plan **SHALL** classify 100% of network segments as IPv4-only, IPv6-only, or dual-stack, and support dual-stack operation on all segments where both address families are required.

## Rationale

A 20,000 to 30,000 GPU training fabric uses a mix of protocols and services with varying IPv4 and IPv6 requirements — BGP unnumbered relies on IPv6 link-local, while many storage and management services still require IPv4 reachability. Without a clear per-segment dual-stack policy, operators risk deploying services on segments that lack the required address family, causing reachability failures that stall training jobs or block management access. An explicit policy ensures that automation templates, firewall rules, and monitoring are configured for the correct address families on each segment.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Segment classification | Every network segment classified as IPv4-only, IPv6-only, or dual-stack |
| Dual-stack segments | Both address families fully operational with independent forwarding |
| Documentation coverage | 100% of network segments have an explicit address family designation |
| Minimum IPv6 capability | All fabric underlay links capable of IPv6 link-local operation |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a documented per-segment address family policy covering all network segments (backend, storage, management, external, fabric underlay); dual-stack segments demonstrate independent forwarding for both IPv4 and IPv6; all fabric underlay links support IPv6 link-local at minimum.
2. **Partial Compliance:** Vendor supports dual-stack on most segments but does not document the address family policy for all segments, or some segments lack the declared address family capability.
3. **Non-Compliance:** Vendor does not define a per-segment address family policy, or the infrastructure cannot support dual-stack operation on segments that require it.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-005

## References

- RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification
- RFC 4213 — Basic Transition Mechanisms for IPv6 Hosts and Routers
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
