# Requirement: REQ-TRN-IP-009

## Title

NAT Prohibition on Backend Training Fabric

## Requirement Statement

The training backend network **SHALL NOT** use network address translation (NAT) between GPU compute nodes participating in collective operations.

## Rationale

RDMA over Converged Ethernet (RoCEv2) transport relies on end-to-end IP address consistency for connection management and memory registration. NAT modifies packet headers in ways that break RDMA queue pair associations, invalidate memory region keys, and add per-packet processing latency that degrades collective operation throughput. At 20,000 to 30,000 GPU scale, even microseconds of additional per-packet latency from NAT devices compound across thousands of flows during all-reduce operations, directly increasing job completion time and reducing GPU utilization.

## Category

- **Domain:** IP Addressing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| NAT restriction scope | All links and paths between GPU compute nodes on the backend training fabric |
| Affected traffic | RoCEv2, GPU-Direct RDMA, and all collective operation traffic |
| Address consistency | Source and destination IP addresses unchanged end-to-end across the backend fabric |
| Applicable address families | IPv4 and IPv6 |

## Compliance Criteria

1. **Full Compliance:** Vendor confirms that no NAT is performed on any path between GPU compute nodes on the backend training fabric; source and destination IP addresses are preserved end-to-end for all collective operation traffic; the design is validated for both IPv4 and IPv6 where deployed.
2. **Partial Compliance:** Vendor avoids NAT on the primary backend paths but uses NAT on secondary or failover paths, or cannot confirm end-to-end address preservation for all traffic types.
3. **Non-Compliance:** Vendor design includes NAT on any path carrying collective operation traffic between GPU compute nodes.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-007

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- InfiniBand Trade Association, RoCEv2 Specification
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
