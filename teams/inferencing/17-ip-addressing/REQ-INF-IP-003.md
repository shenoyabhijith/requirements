# Requirement: REQ-INF-IP-003

## Title

Subnet Sizing for Inference Serving Tiers

## Requirement Statement

The IP addressing plan **SHALL** define subnet sizes for each inference serving tier — frontend, backend RDMA, and management — with each subnet sized to accommodate the maximum planned number of endpoints plus a minimum of 25% growth headroom.

## Rationale

Inference environments have distinct network tiers with different endpoint densities. The frontend tier hosts load balancers and API gateways with relatively few addresses; the backend RDMA tier connects GPU compute nodes with potentially thousands of addresses; and the management tier spans all devices. Subnets sized too small require disruptive renumbering as inference capacity grows; subnets sized too large waste address space and create unnecessarily broad broadcast domains. Tier-specific sizing with growth headroom prevents both problems.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Frontend tier subnets | Sized for load balancers, gateways, and service VIPs plus 25% growth |
| Backend RDMA tier subnets | Sized for all GPU compute node RDMA interfaces plus 25% growth |
| Management tier subnets | Sized for all switch management interfaces, BMCs, and console servers plus 25% growth |
| Subnet boundary alignment | Aligned to summarizable boundaries at leaf-to-spine tier per REQ-TRN-IP-001 |
| Documentation | Subnet allocation table with tier, size, utilization, and growth capacity per subnet |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Subnet sizes are defined per tier with 25% growth headroom; subnets are aligned to summarizable boundaries; a documented allocation table shows utilization and growth capacity.
2. **Partial Compliance:** Subnets are defined per tier but growth headroom is below 25%, or subnets are not aligned to summarizable boundaries.
3. **Non-Compliance:** Subnets are not differentiated by tier, or no growth headroom is allocated.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-003

## References

- RFC 4632 (Classless Inter-domain Routing (CIDR))
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
