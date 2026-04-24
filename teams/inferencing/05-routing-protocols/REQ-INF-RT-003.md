# Requirement: REQ-INF-RT-003
## Title
ECMP Load Balancing Across Inference Fabric
## Requirement Statement
The inference fabric routing layer **SHALL** support Equal-Cost Multi-Path (ECMP) forwarding with a minimum of 32 equal-cost next-hops per destination prefix, with traffic distributed across all active paths using a flow-consistent hashing algorithm that prevents packet reordering within any single TCP or RDMA session.
## Rationale
Inference clusters generate high volumes of short-lived, latency-sensitive flows from client request ingress and model response egress. Without sufficient ECMP path diversity, traffic concentrates on a small number of uplinks, creating hot spots that increase queuing latency and degrade time-to-first-token for active user sessions. Flow-consistent hashing is required to prevent TCP segment reordering, which triggers receiver-side reorder buffers that add latency and consume memory in the inference serving layer. 32-way ECMP provides adequate path diversity for inference traffic patterns while remaining within the forwarding table capacity of modern merchant silicon.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum ECMP next-hop count | ≥ 32 equal-cost next-hops per destination prefix |
| Hashing algorithm | Flow-consistent 5-tuple hash (src IP, dst IP, src port, dst port, protocol) |
| Packet reordering tolerance | Zero intra-flow reordering under ECMP path changes |
| ECMP group update time | ≤ 50 ms to rebalance ECMP group on member failure |
| Verification method | Traffic distribution measurement under synthetic inference request load |
## Compliance Criteria
1. **Full Compliance:** ≥ 32-way ECMP with flow-consistent 5-tuple hashing, zero intra-flow reordering, and ≤ 50 ms ECMP group rebalancing on member failure, verified under synthetic inference load.
2. **Partial Compliance:** ECMP supports 8–31 next-hops, or hashing causes occasional intra-flow reordering, or ECMP group rebalancing exceeds 50 ms but is below 200 ms.
3. **Non-Compliance:** ECMP next-hop count below 8, packet reordering present under normal operation, or ECMP not supported on one or more fabric layers.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
## References
- IETF RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
