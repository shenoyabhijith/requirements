# Requirement: REQ-INF-RT-005
## Title
Routing Protocol Control Plane Isolation for Inference Fabric
## Requirement Statement
The routing protocol control plane **SHALL** operate on dedicated control plane CPU resources with strict rate limiting applied to all data-plane-sourced control plane traffic, ensuring that a data plane traffic burst or application-layer overload event cannot starve routing protocol adjacency maintenance or cause IGP or BGP session drops.
## Rationale
Inference clusters are susceptible to sudden bursts of ARP or NDP traffic when large numbers of inference worker pods are scheduled or rescheduled simultaneously during autoscaling events. Without control plane policing, these bursts can exhaust router CPU resources, causing IS-IS or BGP hello packets to be dropped and adjacencies to flap. In a live inference environment, adjacency flaps trigger reconvergence events that drop active user sessions and generate error responses at the API layer, directly degrading service availability metrics.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Control plane resource isolation | Dedicated CPU queue for IS-IS, BGP, BFD, and ARP/NDP processing |
| CoPP rate limit — routing protocols | ≥ 10,000 PPS guaranteed; excess dropped without impacting routing processes |
| CoPP rate limit — ARP/NDP | ≤ 5,000 PPS per interface; excess dropped |
| Adjacency hold time protection | BGP and IS-IS adjacencies must not drop during 60-second data plane storm |
| Verification method | Induced ARP storm test with simultaneous routing protocol adjacency monitoring |
## Compliance Criteria
1. **Full Compliance:** Dedicated control plane CPU queues enforced, CoPP rate limits applied as specified, no IS-IS or BGP adjacency drops during 60-second induced data plane storm test.
2. **Partial Compliance:** CoPP present but rate limits not enforced on all platforms, or adjacency drops occur during storm test but recover within 2 seconds.
3. **Non-Compliance:** No control plane policing implemented, or IS-IS/BGP adjacencies drop and do not recover during storm test.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-002 (IGP Convergence Time Under Link Failure for Inferencing)
## References
- IETF RFC 6192 (Protecting the Router Control Plane)
- IETF RFC 5880 (Bidirectional Forwarding Detection)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---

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
