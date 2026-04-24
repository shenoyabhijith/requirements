# Requirement: REQ-INF-RT-001
## Title
Interior Routing Protocol Selection for Inference Fabric
## Requirement Statement
The inference data center fabric **SHALL** deploy IS-IS (Intermediate System to Intermediate System) as the sole interior gateway protocol (IGP) across all spine, leaf, and super-spine layers of the inference cluster network, with no mixed IGP deployments permitted within the inferencing routing domain.
## Rationale
An inference cluster serving live production traffic requires an IGP with predictable, low-latency convergence behavior at scale. IS-IS operates natively at Layer 2 and is not subject to the IP addressing constraints that limit OSPF scalability in large flat topologies. IS-IS link-state flooding is more efficient at scale than OSPF LSA propagation, and its support for wide metrics and multi-topology extensions accommodates the heterogeneous link speeds present in a modern inference fabric. Mixed IGP deployments introduce redistribution boundaries that add convergence latency and route instability risk, both of which are directly customer-visible in an inference serving environment.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Required IGP | IS-IS (ISO/IEC 10589) |
| IS-IS level deployment | Level-2 only across spine and super-spine; Level-1-2 at leaf boundaries |
| Mixed IGP prohibition | No OSPF, EIGRP, or RIP permitted within inferencing routing domain |
| Wide metrics | IS-IS wide metrics (TLV 22) mandatory on all interfaces |
| Maximum router count | Validated to ≥ 2,000 IS-IS adjacencies within a single Level-2 domain |
## Compliance Criteria
1. **Full Compliance:** IS-IS deployed exclusively across all fabric layers with wide metrics enabled, Level-2 on spine and super-spine, no mixed IGP, validated at ≥ 2,000 adjacencies.
2. **Partial Compliance:** IS-IS deployed but wide metrics absent on some interfaces, or mixed IGP exists at redistribution boundaries, or adjacency scale validation incomplete.
3. **Non-Compliance:** OSPF or another IGP is the primary routing protocol, or mixed IGP deployment exists without redistribution boundary isolation.
## Dependencies
- REQ-INF-RT-002 (IGP Convergence Time Under Link Failure for Inferencing)
- REQ-INF-RT-003 (ECMP Load Balancing Across Inference Fabric)
## References
- ISO/IEC 10589 (IS-IS Routing Protocol)
- IETF RFC 5305 (IS-IS Extensions for Traffic Engineering)
- IETF RFC 3784 (IS-IS Extensions for Traffic Engineering — Wide Metrics)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
