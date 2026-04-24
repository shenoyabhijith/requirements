# Requirement: REQ-TRN-RT-006
## Title
Fast Reroute and Loop-Free Alternate Path Computation
## Requirement Statement
The training fabric **SHALL** implement IP Fast Reroute (IP FRR) using Loop-Free Alternates (LFA) or Remote LFA (rLFA) on all IS-IS interfaces, providing pre-computed backup paths that activate within 50 ms of link failure detection without waiting for full IGP reconvergence.
## Rationale
Full IGP convergence — even at the 500 ms target in REQ-TRN-RT-002 — is too slow to prevent in-flight RDMA packet loss during a link failure event. IP FRR with pre-computed LFA paths activates a backup next-hop at the forwarding plane level within the BFD detection window, effectively making single link failures invisible to the GPU collective communication layer. Without FRR, every link failure causes a 500 ms traffic black hole that drops RDMA flows and forces collective operation retries across the entire 20,000-GPU job.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| FRR mechanism | LFA (RFC 5286) or Remote LFA (RFC 7490) |
| FRR activation time | ≤ 50 ms from BFD failure detection to backup path active |
| LFA coverage target | ≥ 95% of prefixes must have a valid LFA or rLFA backup |
| Topology requirement | Sufficient redundancy for LFA coverage — vendor must document uncovered prefixes |
| Verification method | Per-prefix LFA coverage report and induced failure test |
## Compliance Criteria
1. **Full Compliance:** LFA or rLFA deployed on all IS-IS interfaces, ≥ 95% prefix LFA coverage, FRR activation ≤ 50 ms verified via induced failure test, uncovered prefixes documented.
2. **Partial Compliance:** LFA coverage between 80% and 95%, or FRR activation between 50 ms and 200 ms, or rLFA not supported for topologies where LFA is insufficient.
3. **Non-Compliance:** LFA coverage below 80%, FRR activation exceeds 200 ms, or IP FRR not implemented on one or more fabric layers.
## Dependencies
- REQ-TRN-RT-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RT-002 (IGP Convergence Time Under Link Failure)
## References
- IETF RFC 5286 (Basic Specification for IP Fast Reroute: Loop-Free Alternates)
- IETF RFC 7490 (Remote Loop-Free Alternate (LFA) Fast Reroute)
- IETF RFC 5880 (Bidirectional Forwarding Detection)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
