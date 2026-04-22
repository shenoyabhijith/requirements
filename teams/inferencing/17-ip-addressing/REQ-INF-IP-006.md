# Requirement: REQ-INF-IP-006

## Title

Address Space Isolation for Multi-Model Multi-Tenant Inference

## Requirement Statement

The addressing plan **SHALL** provide address space isolation between inference tenants and between model serving instances, with each tenant assigned to a non-overlapping address block and no cross-tenant address visibility on shared infrastructure.

## Rationale

Multi-tenant inference platforms serve different customers with different security and compliance requirements. If tenants share address space or can observe each other's addresses through ARP, routing tables, or monitoring, isolation guarantees are violated. Dedicated address blocks per tenant — enforced through VRFs, VLANs, or equivalent segmentation — ensure that tenant traffic is isolated at Layer 3, preventing accidental cross-tenant routing and simplifying security policy enforcement.

## Category

- **Domain:** IP Addressing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Per-tenant address blocks | Non-overlapping address allocation per tenant |
| Cross-tenant visibility | Zero cross-tenant address visibility (no ARP leakage, no shared routing tables) |
| Isolation mechanism | VRFs, VLANs, or equivalent Layer 3 segmentation |
| Scalability | Address isolation scheme supports a minimum of 100 concurrent tenants |
| Multi-model support | Distinct address blocks for distinct model serving instances within a tenant where required |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Each tenant has non-overlapping address blocks; zero cross-tenant address visibility; isolation via VRFs or equivalent; supports 100+ concurrent tenants; multi-model addressing within tenants is supported.
2. **Partial Compliance:** Per-tenant address blocks exist but cross-tenant visibility is possible through shared routing tables, or fewer than 100 tenants are supported.
3. **Non-Compliance:** Tenants share address space, or cross-tenant routing is possible, or no address isolation exists.

## Dependencies

- REQ-INF-IP-002

## References

- RFC 4364 (BGP/MPLS IP Virtual Private Networks (VPNs))
- `research/topics/ip-addressing-scale.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
