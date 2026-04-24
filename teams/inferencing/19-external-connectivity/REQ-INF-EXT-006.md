# Requirement: REQ-INF-EXT-006
## Title
External Interface MTU and Jumbo Frame Support for Inference
## Requirement Statement
All external-facing network interfaces on the inference path **SHALL** support a maximum transmission unit (MTU) of at least 9000 bytes end-to-end with no silent fragmentation permitted at any intermediate hop.
## Rationale
Large inference response payloads, particularly for long-context model outputs and multimodal responses, benefit from reduced segmentation overhead at the network layer. Fragmentation of large response frames introduces reassembly delays at the client and increases packet count on the egress path, which compounds queuing pressure at peak egress throughput. Consistent jumbo frame support across the inference egress path reduces per-packet processing cost and lowers tail latency for large response transfers.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum MTU | ≥ 9000 bytes |
| Scope | End-to-end across all inference ingress and egress path hops |
| Fragmentation policy | No silent fragmentation permitted on any internal hop |
| Verification method | Path MTU discovery (PMTUD) and manual probe at full frame size |
## Compliance Criteria
1. **Full Compliance:** All hops on the inference ingress and egress path support ≥ 9000-byte MTU with no fragmentation, verified via PMTUD and manual probe.
2. **Partial Compliance:** MTU ≥ 9000 on edge interfaces but fragmentation occurs at one or more internal hops.
3. **Non-Compliance:** Any hop enforces MTU ≤ 1500 bytes on the inference path, or PMTUD is blocked.
## Dependencies
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
- REQ-INF-EXT-003 (Inferencing Response Egress Throughput Capacity)
## References
- IETF RFC 4821 (Packetization Layer Path MTU Discovery)
- OCP Open Rack Standards (data center fabric external connectivity)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
