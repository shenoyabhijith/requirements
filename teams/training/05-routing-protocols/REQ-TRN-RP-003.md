# Requirement: REQ-TRN-RP-003
## Title
ECMP Load Balancing Across Training Fabric
## Requirement Statement
The training fabric routing layer **SHALL** support Equal-Cost Multi-Path (ECMP) forwarding with a minimum of 64 equal-cost next-hops per destination prefix, with traffic distributed across all active paths using a flow-consistent hashing algorithm that minimizes packet reordering within any single RDMA flow.
## Rationale
A 20,000-GPU training cluster generates massive east-west traffic from collective communication operations. Without wide ECMP, traffic concentrates on a small number of paths, creating hot spots that increase latency and packet loss for AllReduce operations. 64-way ECMP across spine links provides sufficient path diversity to distribute flows across the full bisection bandwidth of the fabric. Flow-consistent hashing (typically using 5-tuple) is required to prevent packet reordering within RDMA flows, which would trigger retransmissions and degrade collective operation throughput.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum ECMP next-hop count | ≥ 64 equal-cost next-hops per destination prefix |
| Hashing algorithm | Flow-consistent 5-tuple hash (src IP, dst IP, src port, dst port, protocol) |
| Packet reordering tolerance | Zero intra-flow reordering under ECMP path changes |
| ECMP group update time | ≤ 100 ms to rebalance ECMP group on member failure |
| Verification method | Traffic matrix measurement under synthetic AllReduce workload |
## Compliance Criteria
1. **Full Compliance:** ≥ 64-way ECMP with flow-consistent 5-tuple hashing, zero intra-flow reordering, and ≤ 100 ms ECMP group rebalancing on member failure, verified under AllReduce synthetic load.
2. **Partial Compliance:** ECMP supports 16–63 next-hops, or hashing causes occasional intra-flow reordering, or ECMP group rebalancing exceeds 100 ms but is below 500 ms.
3. **Non-Compliance:** ECMP next-hop count below 16, packet reordering present under normal operation, or ECMP not supported on one or more fabric layers.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-EXT-004 (High-Throughput Dataset Ingestion Bandwidth)
## References
- IETF RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
