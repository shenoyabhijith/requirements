# Requirement: REQ-TRN-IP-001

## Title

Hierarchical IP Address Allocation Plan

## Requirement Statement

The training fabric **SHALL** use a documented IP addressing plan for all routed links, loopbacks, gateways, and service attachment points, organized in a hierarchical structure that encodes pod, rack, rail, and functional role into the address scheme and supports a minimum of 20,000 GPUs with capacity to scale to 30,000 GPUs without renumbering existing allocations.

## Rationale

Distributed training jobs span thousands of GPU compute nodes across hundreds of racks; a flat or ad-hoc addressing scheme leads to fragmentation, summarization failures, and provisioning errors that grow with scale. A hierarchical plan that maps directly to the physical and logical topology enables efficient route aggregation, simplifies troubleshooting by making device location readable from its address, and allows automation pipelines to derive addresses deterministically. Without this structure, operators face costly renumbering events and prolonged incident resolution times that increase job completion time.

## Category

- **Domain:** IP Addressing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum GPU scale | 20,000 GPUs at initial deployment |
| Maximum GPU scale without renumbering | 30,000 GPUs |
| Address hierarchy levels | Pod, rack, rail, and functional role encoded in octet boundaries |
| Minimum address capacity | 100,000 IPv4 addresses across all segments (compute, storage, management, fabric P2P, loopbacks) |
| Address block size | Minimum /11 from RFC 1918 10.0.0.0/8 space, or equivalent |
| Functional categorization | 100% of allocated address blocks categorized as underlay transport, overlay function, or management/service access |
| Route summarization | Subnet allocations aligned to summarizable boundaries at leaf-to-spine and spine-to-super-spine tier boundaries |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a documented addressing plan that encodes pod, rack, rail, and function into the address hierarchy; the plan accommodates at least 100,000 addresses and scales from 20,000 to 30,000 GPUs without renumbering existing assignments; 100% of allocated blocks are categorized as underlay transport, overlay function, or management/service access; subnets are aligned to summarizable boundaries at each fabric tier.
2. **Partial Compliance:** Vendor provides a hierarchical plan that meets the address capacity requirement but does not encode all four levels (pod, rack, rail, function), leaves some address blocks uncategorized by function, or requires partial renumbering to scale beyond 20,000 GPUs.
3. **Non-Compliance:** Vendor provides a flat addressing scheme, the plan cannot accommodate 30,000 GPUs without renumbering existing allocations, or address blocks are assigned without identifying their network-layer role.

## Dependencies

- None

## References

- RFC 1918 (Address Allocation for Private Internets)
- RFC 4632 (Classless Inter-domain Routing (CIDR))
- RFC 7938 (Use of BGP in Large-Scale Data Centers (Section 5, addressing guidance))
- RFC 8365 (A Network Virtualization Overlay Solution Using EVPN)
- `research/topics/ip-addressing-scale.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-02*
*Status: Draft*
