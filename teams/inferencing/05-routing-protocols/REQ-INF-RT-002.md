# Requirement: REQ-INF-RT-002

## Title

EVPN-VXLAN Overlay with MAC-VRF Support for Multi-Tenant Inference

## Requirement Statement

The network fabric **SHALL** support EVPN-VXLAN overlay with both Type-2 (MAC/IP) and Type-5 (IP prefix) route types to enable Layer 2 and Layer 3 tenant isolation for multi-tenant inference services.

## Rationale

Inferencing environments frequently serve multiple models, customers, or business units on shared GPU infrastructure. Each tenant requires isolated network domains to prevent traffic leakage, enforce per-tenant security policies, and allow overlapping address space. Unlike single-tenant training backends where Type-5 IP-VRF suffices, multi-tenant inferencing requires MAC-VRF (Type-2) for tenant-specific Layer 2 segments supporting service discovery, health checks, and load balancer integration. Without full EVPN support, tenant isolation must rely on fragile ACL-based approaches that do not scale.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| EVPN route types | Type-2 (MAC/IP advertisement) and Type-5 (IP prefix) |
| Tenant scale | Minimum 64 concurrent VRF instances |
| VXLAN VNI scale | Minimum 4,000 active VNIs |
| Encapsulation overhead | 50 bytes VXLAN; MTU adjusted to preserve 9,000-byte payload |
| Symmetric IRB | Supported for inter-subnet routing within a tenant |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates EVPN-VXLAN with both Type-2 and Type-5 routes; supports at least 64 VRF instances and 4,000 VNIs concurrently; symmetric IRB is operational for inter-subnet routing; MTU accommodates VXLAN overhead without fragmenting 9,000-byte payloads.
2. **Partial Compliance:** Vendor supports EVPN-VXLAN but only Type-5 (IP-VRF), or supports fewer than 64 VRFs or 4,000 VNIs, or does not support symmetric IRB.
3. **Non-Compliance:** Vendor does not support EVPN-VXLAN, or tenant isolation relies solely on ACLs without overlay encapsulation.

## Dependencies

- None

## References

- RFC 7432 — BGP MPLS-Based Ethernet VPN
- RFC 8365 — A Network Virtualization Overlay Solution Using EVPN
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
