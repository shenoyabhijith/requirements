# Requirement: REQ-TRN-RP-005
## Title
Routing Protocol Control Plane Isolation from Data Plane
## Requirement Statement
The routing protocol control plane **SHALL** operate on dedicated control plane CPU resources with strict rate limiting applied to all data-plane-sourced control plane traffic (CP policing), ensuring that a data plane traffic storm or DDoS event cannot starve routing protocol adjacency maintenance or cause IGP/BGP session drops.
## Rationale
At 20,000-GPU scale, a single misconfigured or malfunctioning GPU server can generate millions of packets per second toward the network control plane through ARP storms, broadcast floods, or malformed routing packets. Without control plane policing (CoPP), these events can exhaust router CPU resources, causing IS-IS or BGP hello packets to be dropped and adjacencies to flap. Adjacency flaps trigger reconvergence events that idle GPU collectives, making control plane isolation a direct dependency of training job stability.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Control plane resource isolation | Dedicated CPU queue for IS-IS, BGP, BFD, and ARP processing |
| CoPP rate limit — routing protocols | ≥ 10,000 PPS guaranteed; excess dropped without impacting routing processes |
| CoPP rate limit — ARP/ND | ≤ 5,000 PPS per interface; excess dropped |
| Adjacency hold time protection | BGP and IS-IS adjacencies must not drop during 60-second data plane storm |
| Verification method | Induced data plane storm test with simultaneous control plane monitoring |
## Compliance Criteria
1. **Full Compliance:** Dedicated control plane CPU queues enforced, CoPP rate limits applied as specified, no IS-IS or BGP adjacency drops during 60-second induced data plane storm test.
2. **Partial Compliance:** CoPP present but rate limits not enforced on all platforms, or adjacency drops occur during storm test but recover within 5 seconds.
3. **Non-Compliance:** No control plane policing implemented, or IS-IS/BGP adjacencies drop and do not recover during storm test.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RP-002 (IGP Convergence Time Under Link Failure)
## References
- IETF RFC 6192 (Protecting the Router Control Plane)
- IETF RFC 5880 (Bidirectional Forwarding Detection)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
