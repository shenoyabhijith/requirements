# Requirement: REQ-TRN-IP-002

## Title

Reserved Address Space for Future Growth

## Requirement Statement

The IP address plan **SHALL** reserve at least 50% of the total allocated address space beyond the initial 20,000-GPU deployment footprint to accommodate expansion to 30,000 GPUs, new network segments, and infrastructure services without renumbering existing assignments.

## Rationale

Training clusters frequently scale up as new GPU compute nodes and racks are added to meet growing model sizes and throughput demands. If the address plan is sized only for the initial deployment, expansion forces disruptive renumbering that can take racks offline, break automation templates, and interrupt running training jobs. Reserving growth headroom within the original supernet ensures seamless scaling and protects job completion time during expansion phases.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum reserved capacity | 50% of allocated address space beyond initial deployment |
| Growth target | Scale from 20,000 to 30,000 GPUs using reserved space |
| Renumbering constraint | Zero renumbering of existing assignments during expansion |
| IPv4 allocation source | RFC 1918 10.0.0.0/8 private address space |
| IPv6 allocation source | RFC 4193 unique local address (ULA) space or globally routable /48 per datacenter |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor address plan allocates a supernet with at least 50% unused capacity beyond the initial 20,000-GPU deployment; reserved blocks are pre-assigned to specific growth zones (pods, racks) and the plan demonstrates scaling to 30,000 GPUs with zero renumbering of existing addresses.
2. **Partial Compliance:** Vendor reserves growth capacity but less than 50%, or reserved space is not pre-mapped to specific expansion zones, or minor renumbering is required for some segments during expansion.
3. **Non-Compliance:** Vendor address plan is sized only for the initial deployment, or scaling to 30,000 GPUs requires renumbering existing allocations.

## Dependencies

- REQ-TRN-IP-001

## References

- RFC 1918 (Address Allocation for Private Internets)
- RFC 4193 (Unique Local IPv6 Unicast Addresses)
- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
