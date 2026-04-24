# Requirement: REQ-INF-RT-002
## Title
IGP Convergence Time Under Link Failure for Inference
## Requirement Statement
The interior routing protocol **SHALL** achieve full fabric-wide route convergence within 200 ms following any single link or node failure anywhere in the inference cluster network, with BFD-assisted failure detection on all IS-IS adjacencies.
## Rationale
Inference clusters serve live, latency-sensitive user sessions where any routing convergence event causes active requests to time out and return errors directly to end users. The 200 ms convergence target is stricter than the 500 ms training requirement because inference request timeouts at the application layer are typically set between 500 ms and 2 seconds, leaving a narrow window for network recovery before the serving layer marks a request as failed. BFD-assisted detection reduces the failure detection window from the IS-IS hello interval to sub-50 ms, ensuring reconvergence begins immediately upon link loss rather than waiting for protocol hello expiry.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum fabric-wide convergence time | ≤ 200 ms from link failure detection to full route convergence |
| BFD requirement | Mandatory on all IS-IS adjacencies |
| BFD detection timer | ≤ 50 ms (3 × 50 ms interval or equivalent) |
| Convergence measurement scope | All affected prefixes across spine, leaf, and super-spine layers |
| Test method | Induced link failure under peak inference request load |
## Compliance Criteria
1. **Full Compliance:** Full fabric-wide convergence ≤ 200 ms with BFD detection ≤ 50 ms on all IS-IS adjacencies, verified under peak inference load via induced failure test.
2. **Partial Compliance:** Convergence between 200 ms and 1 second, or BFD detection between 50 ms and 300 ms, or BFD absent on a subset of adjacencies.
3. **Non-Compliance:** Convergence exceeds 1 second under any single failure, or BFD is not deployed on IS-IS adjacencies.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
## References
- IETF RFC 5880 (Bidirectional Forwarding Detection)
- IETF RFC 5308 (Routing IPv6 with IS-IS)
- ISO/IEC 10589 (IS-IS Routing Protocol)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
