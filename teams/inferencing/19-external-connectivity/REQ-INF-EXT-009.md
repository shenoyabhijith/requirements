# Requirement: REQ-INF-EXT-009
## Title
BGP Route Convergence Time for Inferencing Endpoints
## Requirement Statement
The external BGP peering configuration for inferencing endpoints **SHALL** achieve full route convergence within 15 seconds following any single peer failure or planned maintenance event, with BFD enabled on all external BGP sessions.
## Rationale
Inferencing endpoints advertise routes to client-facing anycast or unicast prefixes that must remain reachable during routing events. BGP convergence delays cause inference traffic to be black-holed or misrouted, resulting in connection timeouts for active user sessions. The 15-second bound for inferencing is half the 30-second target for training, reflecting the real-time availability requirement of production inference serving versus the more fault-tolerant nature of batch training pipelines.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum convergence time | ≤ 15 seconds from failure detection to full route convergence |
| Trigger events | Peer link failure, planned peer withdrawal, prefix withdrawal |
| BFD requirement | Mandatory on all external BGP sessions |
| Verification method | Route table polling during induced peer failure under peak inference load |
## Compliance Criteria
1. **Full Compliance:** Full route convergence within 15 seconds with BFD enabled on all external BGP sessions, verified via induced failure test under peak load.
2. **Partial Compliance:** Convergence between 15 and 60 seconds, or BFD absent on one or more BGP sessions.
3. **Non-Compliance:** Convergence exceeds 60 seconds, or BFD is not supported on external BGP sessions.
## Dependencies
- REQ-INF-EXT-001 (Inferencing Endpoint External Network Uplink Redundancy)
## References
- IETF RFC 5880 (Bidirectional Forwarding Detection)
- IETF RFC 4271 (A Border Gateway Protocol 4)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
