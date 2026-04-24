# Requirement: REQ-INF-RT-010
## Title
Routing Protocol Graceful Restart and Non-Stop Routing for Inference
## Requirement Statement
All routing nodes in the inference fabric **SHALL** support Graceful Restart (GR) for both IS-IS and BGP, and Non-Stop Routing (NSR) on all dual-supervisor platforms, ensuring that a routing process restart or supervisor failover does not cause adjacency resets, reconvergence events, or dropped inference sessions.
## Rationale
Routing software updates, process restarts, and supervisor failovers are routine operational events. In a training environment, these events cause pipeline stalls that can be recovered. In an inference environment, the same events cause active user sessions to receive errors or experience latency spikes that are directly customer-visible. NSR ensures that the standby supervisor maintains fully synchronized routing state so that a supervisor switchover is transparent to the network and to active inference sessions. Graceful Restart ensures that peer devices continue forwarding along stale routes during a process restart rather than withdrawing reachability.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| IS-IS Graceful Restart | RFC 5306 compliant, restart interval ≤ 90 seconds |
| BGP Graceful Restart | RFC 4724 compliant, restart time ≤ 90 seconds |
| Non-Stop Routing (NSR) | Required on all dual-supervisor chassis platforms |
| Adjacency preservation | Zero adjacency resets during GR or NSR switchover event |
| Stale route forwarding | Stale routes forwarded during GR window; purged on expiry |
## Compliance Criteria
1. **Full Compliance:** IS-IS GR (RFC 5306) and BGP GR (RFC 4724) implemented with ≤ 90 s restart intervals, NSR on all dual-supervisor platforms, zero adjacency resets during induced restart test.
2. **Partial Compliance:** GR implemented but restart interval exceeds 90 seconds, NSR not available on all dual-supervisor platforms, or brief adjacency flap occurs during GR event.
3. **Non-Compliance:** Graceful Restart not supported for IS-IS or BGP, or supervisor failover causes full adjacency reset and fabric reconvergence.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-002 (IGP Convergence Time Under Link Failure for Inferencing)
## References
- IETF RFC 5306 (Restart Signaling for IS-IS)
- IETF RFC 4724 (Graceful Restart Mechanism for BGP)
- IETF RFC 4781 (Graceful Restart Mechanism for BGP with MPLS)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
