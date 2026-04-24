# Requirement: REQ-INF-RT-008
## Title
Routing Table Scale and RIB/FIB Capacity for Inference
## Requirement Statement
Every routing node in the inference fabric **SHALL** support a minimum Routing Information Base (RIB) capacity of 1 million IPv4/IPv6 prefixes and a Forwarding Information Base (FIB) capacity of 500,000 prefixes in hardware, with no software forwarding fallback permitted for any prefix in the inferencing routing domain.
## Rationale
An inference cluster with per-endpoint host routes, VXLAN overlay prefixes for multi-model tenancy, external BGP prefixes for client reachability, and management network routes generates a substantial routing table. Hardware FIB forwarding is required to meet the sub-microsecond per-hop forwarding latency needed to keep network contribution to TTFT within the 2 ms budget defined in REQ-INF-EXT-004. Software forwarding fallback introduces orders-of-magnitude higher latency per hop and is incompatible with the latency SLAs of interactive inference serving.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum RIB capacity | ≥ 1,000,000 IPv4 and IPv6 prefixes combined |
| Minimum hardware FIB capacity | ≥ 500,000 prefixes in TCAM or equivalent hardware table |
| Software forwarding fallback | Not permitted for any prefix in the inference domain |
| FIB utilization alerting | Operator alert at ≥ 80% FIB utilization |
| Scale validation | Vendor must demonstrate capacity under a synthetic full-table test |
## Compliance Criteria
1. **Full Compliance:** RIB ≥ 1M prefixes, hardware FIB ≥ 500K prefixes, no software fallback, FIB utilization alerting at 80%, capacity validated under synthetic full-table test.
2. **Partial Compliance:** RIB between 300K and 1M prefixes, or hardware FIB between 200K and 500K prefixes, or software fallback occurs only for non-inference prefixes.
3. **Non-Compliance:** RIB below 300K prefixes, hardware FIB below 200K prefixes, or software forwarding fallback occurs for any inference domain prefix.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-004 (BGP Underlay and Overlay Routing Architecture for Inferencing)
## References
- IETF RFC 4271 (A Border Gateway Protocol 4)
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
