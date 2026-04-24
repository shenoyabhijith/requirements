# Requirement: REQ-TRN-RT-010
## Title
Routing Protocol Graceful Restart and Non-Stop Routing
## Requirement Statement
All routing nodes in the training fabric **SHALL** support Graceful Restart (GR) for both IS-IS and BGP, and Non-Stop Routing (NSR) on all dual-supervisor platforms, ensuring that a routing process restart or supervisor failover does not cause adjacency resets or trigger reconvergence events visible to peer devices.
## Rationale
Routing software updates, process restarts due to memory faults, and supervisor failovers are routine maintenance events in a large-scale fabric. Without Graceful Restart, any routing process restart drops all adjacencies and triggers fabric-wide reconvergence, idling the 20,000-GPU training job for the duration of the convergence event. NSR ensures that the standby supervisor maintains a fully synchronized routing state such that a supervisor switchover is completely transparent to the network, maintaining training job continuity during hardware maintenance events.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| IS-IS Graceful Restart | RFC 5306 compliant, restart interval ≤ 120 seconds |
| BGP Graceful Restart | RFC 4724 compliant, restart time ≤ 120 seconds |
| Non-Stop Routing (NSR) | Required on all dual-supervisor chassis platforms |
| Adjacency preservation | Zero adjacency resets during GR or NSR switchover event |
| Stale route forwarding | Stale routes forwarded during GR window; purged on expiry |
## Compliance Criteria
1. **Full Compliance:** IS-IS GR (RFC 5306) and BGP GR (RFC 4724) implemented with ≤ 120 s restart intervals, NSR on all dual-supervisor platforms, zero adjacency resets during induced restart test.
2. **Partial Compliance:** GR implemented but restart interval exceeds 120 seconds, NSR not available on all dual-supervisor platforms, or brief adjacency flap occurs during GR event.
3. **Non-Compliance:** Graceful Restart not supported for IS-IS or BGP, or supervisor failover causes full adjacency reset and fabric reconvergence.
## Dependencies
- REQ-TRN-RT-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RT-002 (IGP Convergence Time Under Link Failure)
## References
- IETF RFC 5306 (Restart Signaling for IS-IS)
- IETF RFC 4724 (Graceful Restart Mechanism for BGP)
- IETF RFC 4781 (Graceful Restart Mechanism for BGP with MPLS)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
