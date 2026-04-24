# Requirement: REQ-INF-RT-006
## Title
Fast Reroute and Loop-Free Alternate Path Computation for Inference
## Requirement Statement
The inference fabric **SHALL** implement IP Fast Reroute (IP FRR) using Loop-Free Alternates (LFA) or Remote LFA (rLFA) on all IS-IS interfaces, providing pre-computed backup paths that activate within 30 ms of link failure detection without waiting for full IGP reconvergence.
## Rationale
Even at the 200 ms IGP convergence target defined in REQ-INF-RT-002, active inference requests in flight during a link failure event will experience packet loss sufficient to trigger TCP retransmissions or application-level timeouts. IP FRR with pre-computed LFA paths activates a backup next-hop at the forwarding plane level within the BFD detection window, making single link failures transparent to the inference serving layer. The 30 ms FRR activation target for inference is tighter than the 50 ms training target, reflecting the lower tolerance for packet loss on interactive user-facing TCP sessions compared to RDMA collective operations.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| FRR mechanism | LFA (RFC 5286) or Remote LFA (RFC 7490) |
| FRR activation time | ≤ 30 ms from BFD failure detection to backup path active |
| LFA coverage target | ≥ 95% of prefixes must have a valid LFA or rLFA backup |
| Topology requirement | Sufficient redundancy for LFA coverage — vendor must document uncovered prefixes |
| Verification method | Per-prefix LFA coverage report and induced failure test under peak inference load |
## Compliance Criteria
1. **Full Compliance:** LFA or rLFA deployed on all IS-IS interfaces, ≥ 95% prefix LFA coverage, FRR activation ≤ 30 ms verified via induced failure test, uncovered prefixes documented.
2. **Partial Compliance:** LFA coverage between 80% and 95%, or FRR activation between 30 ms and 100 ms, or rLFA not supported for topologies where LFA is insufficient.
3. **Non-Compliance:** LFA coverage below 80%, FRR activation exceeds 100 ms, or IP FRR not implemented on one or more fabric layers.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-002 (IGP Convergence Time Under Link Failure for Inferencing)
## References
- IETF RFC 5286 (Basic Specification for IP Fast Reroute: Loop-Free Alternates)
- IETF RFC 7490 (Remote Loop-Free Alternate (LFA) Fast Reroute)
- IETF RFC 5880 (Bidirectional Forwarding Detection)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
