# Requirement: REQ-TRN-RP-008
## Title
Routing Table Scale and RIB/FIB Capacity
## Requirement Statement
Every routing node in the training fabric **SHALL** support a minimum Routing Information Base (RIB) capacity of 2 million IPv4/IPv6 prefixes and a Forwarding Information Base (FIB) capacity of 1 million prefixes in hardware, with no software forwarding fallback permitted for any prefix in the training routing domain.
## Rationale
A 20,000-GPU cluster with per-GPU or per-server host routes, VXLAN overlay prefixes, external BGP full-table prefixes, and management network routes generates a substantial routing table. Undersized RIB or FIB capacity causes route installation failures that result in traffic black holes or silent software forwarding fallback, which introduces orders-of-magnitude higher forwarding latency and degrades RDMA collective throughput. Hardware FIB forwarding is required to meet the sub-microsecond forwarding latency required for GPU collective operations.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum RIB capacity | ≥ 2,000,000 IPv4 and IPv6 prefixes combined |
| Minimum hardware FIB capacity | ≥ 1,000,000 prefixes in TCAM or equivalent hardware table |
| Software forwarding fallback | Not permitted for any prefix in the training domain |
| FIB utilization alerting | Operator alert at ≥ 80% FIB utilization |
| Scale validation | Vendor must demonstrate capacity under a synthetic full-table test |
## Compliance Criteria
1. **Full Compliance:** RIB ≥ 2M prefixes, hardware FIB ≥ 1M prefixes, no software fallback, FIB utilization alerting at 80%, capacity validated under synthetic full-table test.
2. **Partial Compliance:** RIB between 500K and 2M prefixes, or hardware FIB between 500K and 1M prefixes, or software fallback occurs only for non-training prefixes.
3. **Non-Compliance:** RIB below 500K prefixes, hardware FIB below 500K prefixes, or software forwarding fallback occurs for any training domain prefix.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RP-004 (BGP Underlay and Overlay Routing Architecture)
## References
- IETF RFC 4271 (A Border Gateway Protocol 4)
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
