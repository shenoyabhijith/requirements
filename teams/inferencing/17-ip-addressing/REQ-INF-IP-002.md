# Requirement: REQ-INF-IP-002

## Title

Multi-Tenant Address Isolation for Inference Services

## Requirement Statement

The IP addressing plan **SHALL** support per-tenant address isolation using dedicated VRF address space for a minimum of 64 concurrent tenants, allowing overlapping IP ranges between tenants without conflict.

## Rationale

Multi-tenant inferencing environments serve multiple customers, models, or business units on shared GPU infrastructure. Each tenant may use its own preferred address ranges, which can overlap with other tenants. Without per-tenant address isolation, overlapping addresses cause routing conflicts that misdirect inference traffic between tenants — a security violation and a reliability failure. Dedicated per-tenant VRF address space ensures complete isolation while allowing each tenant full autonomy over its internal addressing.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum tenant count | 64 concurrent tenants with isolated address space |
| Address overlap support | Overlapping IP ranges permitted between tenants |
| Isolation mechanism | Per-tenant VRF with independent routing and forwarding tables |
| Management reachability | Tenant address space isolated from management and fabric underlay address space |
| IPAM tracking | IPAM system tracks per-tenant allocations independently |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates at least 64 concurrent tenants with isolated VRF address space; overlapping IP ranges between tenants do not cause routing conflicts; tenant address space is fully isolated from management and underlay; IPAM tracks per-tenant allocations independently.
2. **Partial Compliance:** Vendor supports per-tenant isolation but for fewer than 64 tenants, or does not permit overlapping address ranges between tenants.
3. **Non-Compliance:** Vendor does not support per-tenant address isolation, or all tenants share a single routing domain.

## Dependencies

- REQ-INF-RT-002

## References

- RFC 4364 — BGP/MPLS IP Virtual Private Networks (VPNs)
- RFC 8365 — A Network Virtualization Overlay Solution Using EVPN
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
