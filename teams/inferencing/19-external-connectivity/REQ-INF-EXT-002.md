# Requirement: REQ-INF-EXT-002
## Title
Inferencing Traffic Ingress Throughput Capacity
## Requirement Statement
The external network **SHALL** support sustained ingress throughput of at least 800 Gbps to accommodate peak inference request volume across all active model endpoints without packet loss exceeding 0.001% under steady-state load.
## Rationale
A large-scale inference cluster serving multiple concurrent model deployments receives high request volumes from geographically distributed clients. Peak ingress traffic includes request payloads, token streaming acknowledgements, and control-plane signaling. Insufficient ingress capacity causes upstream queuing at the network edge, introducing latency spikes that violate time-to-first-token (TTFT) SLAs. The 0.001% loss target is stricter than training due to the direct impact on interactive user sessions.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum sustained ingress throughput | ≥ 800 Gbps |
| Maximum packet loss rate | ≤ 0.001% under steady-state peak load |
| Congestion management | ECN-enabled on all external-facing interfaces |
| Test duration | Minimum 10 minutes at full target rate |
## Compliance Criteria
1. **Full Compliance:** Vendor demonstrates sustained ≥ 800 Gbps ingress throughput with measured packet loss ≤ 0.001% over a 10-minute test window, with ECN enabled on all external-facing interfaces.
2. **Partial Compliance:** Throughput below 800 Gbps but above 400 Gbps, or packet loss between 0.001% and 0.01%, or ECN not enabled on all external interfaces.
3. **Non-Compliance:** Vendor cannot sustain 400 Gbps or more of ingress throughput, or packet loss exceeds 0.01% under stated test conditions.
## Dependencies
- None
## References
- IETF RFC 3168 (Explicit Congestion Notification)
- OCP Open Rack Standards (data center fabric external connectivity)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
