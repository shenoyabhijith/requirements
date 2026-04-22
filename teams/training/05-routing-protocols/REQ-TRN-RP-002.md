# Requirement: REQ-TRN-RP-002
## Title
IGP Convergence Time Under Link Failure
## Requirement Statement
The interior routing protocol **SHALL** achieve full fabric-wide route convergence within 500 ms following any single link or node failure anywhere in the 20,000-GPU training cluster network, with BFD-assisted failure detection on all IS-IS adjacencies.
## Rationale
GPU collective communication operations such as AllReduce and AllGather are synchronization barriers — all participating GPUs must complete each step before the next begins. A routing convergence event lasting more than 500 ms causes in-flight RDMA flows to time out and triggers collective operation retries or job-level failures, idling the entire 20,000-GPU job. BFD-assisted detection reduces the failure detection window from the IS-IS hello interval (typically 3–10 seconds) to sub-50 ms, ensuring that the convergence timer starts immediately upon link loss rather than after a protocol hello timeout.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum fabric-wide convergence time | ≤ 500 ms from link failure detection to full route convergence |
| BFD requirement | Mandatory on all IS-IS adjacencies |
| BFD detection timer | ≤ 50 ms (3 × 50 ms interval or equivalent) |
| Convergence measurement scope | All affected prefixes across spine, leaf, and super-spine layers |
| Test method | Induced link failure under full training traffic load |
## Compliance Criteria
1. **Full Compliance:** Full fabric-wide convergence ≤ 500 ms with BFD detection ≤ 50 ms on all IS-IS adjacencies, verified under full training load via induced failure test.
2. **Partial Compliance:** Convergence between 500 ms and 2 seconds, or BFD detection between 50 ms and 300 ms, or BFD absent on a subset of adjacencies.
3. **Non-Compliance:** Convergence exceeds 2 seconds under any single failure, or BFD is not deployed on IS-IS adjacencies.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
## References
- IETF RFC 5880 (Bidirectional Forwarding Detection)
- IETF RFC 5308 (Routing IPv6 with IS-IS)
- ISO/IEC 10589 (IS-IS Routing Protocol)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
