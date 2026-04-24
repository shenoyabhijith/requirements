# Requirement: REQ-INF-RT-009
## Title
Anycast Routing Protocol Support for Inference Endpoints
## Requirement Statement
The inference routing layer **SHALL** support anycast prefix advertisement from multiple geographically distributed inference PoPs via eBGP, with consistent prefix advertisement and withdrawal propagation completing within 15 seconds of a PoP health state change, and no traffic directed to an unhealthy PoP more than 15 seconds after its withdrawal.
## Rationale
Inference endpoints use anycast routing to direct clients to the nearest healthy serving location. The routing protocol layer must propagate PoP health state changes — triggered by overload, hardware failure, or planned maintenance — rapidly enough to redirect in-flight client connections before TCP or HTTP timeouts occur at the application layer. A 15-second propagation bound limits the window during which clients are routed to a degraded or unavailable PoP, directly bounding the user-visible error rate during failover events.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Anycast advertisement mechanism | eBGP prefix advertisement from each active PoP |
| Propagation time for withdrawal | ≤ 15 seconds from PoP health state change to full withdrawal propagation |
| Unhealthy PoP traffic cutoff | No traffic directed to withdrawn PoP more than 15 seconds post-withdrawal |
| Health check integration | BGP conditional advertisement tied to PoP health probe results |
| Minimum PoP count | ≥ 3 simultaneously advertising PoPs |
## Compliance Criteria
1. **Full Compliance:** eBGP anycast with ≤ 15 s withdrawal propagation, BGP conditional advertisement tied to health probes, verified cutoff within 15 s of induced PoP failure, ≥ 3 PoPs active.
2. **Partial Compliance:** Propagation between 15 s and 60 s, health check integration absent requiring manual withdrawal, or fewer than 3 PoPs supported.
3. **Non-Compliance:** No anycast routing support, propagation exceeds 60 s, or traffic continues to unhealthy PoP beyond 60 s after withdrawal.
## Dependencies
- REQ-INF-RT-004 (BGP Underlay and Overlay Routing Architecture for Inferencing)
- REQ-INF-EXT-011 (Anycast Routing and Geographic Traffic Distribution)
## References
- IETF RFC 7094 (Architectural Considerations of IP Anycast)
- IETF RFC 4271 (A Border Gateway Protocol 4)
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
