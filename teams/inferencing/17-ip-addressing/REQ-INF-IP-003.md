# Requirement: REQ-INF-IP-003

## Title

NAT Policy for Inference External Boundary

## Requirement Statement

The network **SHALL** prohibit NAT on all backend paths between GPU compute nodes performing distributed inference, while permitting NAT at the external connectivity boundary where client traffic enters the inference fabric.

## Rationale

Distributed inference workloads that span multiple GPU compute nodes use RDMA or high-performance transport protocols that require end-to-end address consistency on backend paths — NAT on these paths breaks connection state and adds per-packet latency. However, client-facing inference API endpoints often require NAT at the external boundary to translate between public or corporate addresses and internal service VIPs. This dual policy ensures backend performance is protected while maintaining standard network security practices at the perimeter.

## Category

- **Domain:** IP Addressing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Backend NAT restriction | No NAT on any path between GPU compute nodes performing distributed inference |
| External boundary NAT | Permitted at the external connectivity boundary for client-facing traffic |
| Address consistency | Source and destination IP unchanged end-to-end on backend paths |
| NAT boundary documentation | Clear identification of which interfaces perform NAT and which do not |

## Compliance Criteria

1. **Full Compliance:** Vendor confirms zero NAT on all backend paths between GPU compute nodes; NAT is deployed only at the documented external boundary; the design clearly identifies NAT and non-NAT interfaces; backend address consistency is verified end-to-end.
2. **Partial Compliance:** Vendor avoids NAT on most backend paths but cannot guarantee it on all paths, or the NAT boundary is not clearly documented.
3. **Non-Compliance:** Vendor applies NAT on backend paths between GPU compute nodes, or no distinction is made between backend and external NAT policy.

## Dependencies

- None

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
