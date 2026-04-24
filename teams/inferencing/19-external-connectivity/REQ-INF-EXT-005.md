# Requirement: REQ-INF-EXT-005
## Title
External Load Balancer Throughput and Connection Capacity
## Requirement Statement
The external load balancing layer **SHALL** support a minimum of 10 million concurrent TCP connections and sustain a new connection establishment rate of at least 500,000 connections per second without exceeding 1 ms of added latency per connection under peak load.
## Rationale
Inferencing clusters serving streaming token responses maintain long-lived TCP connections per active user session. At scale, concurrent session counts can reach tens of millions across a large deployment. Load balancer connection table exhaustion causes new requests to be rejected or queued, manifesting as connection timeout errors for end users. The 500,000 new connections-per-second rate accommodates burst onboarding events such as viral traffic spikes without dropping requests at the network edge.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum concurrent TCP connections | ≥ 10 million |
| New connection rate | ≥ 500,000 connections per second |
| Maximum added latency per connection | ≤ 1 ms at P99 |
| Health check interval | ≤ 5 seconds per backend endpoint |
## Compliance Criteria
1. **Full Compliance:** Load balancer sustains ≥ 10 million concurrent connections and ≥ 500,000 new connections per second with ≤ 1 ms added latency at P99, verified under peak load test.
2. **Partial Compliance:** Concurrent connections between 5 million and 10 million, or new connection rate between 200,000 and 500,000 per second, or added latency between 1 ms and 5 ms.
3. **Non-Compliance:** Concurrent connections below 5 million, new connection rate below 200,000 per second, or added latency exceeds 5 ms.
## Dependencies
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
## References
- IETF RFC 7414 (TCP Roadmap)
- OCP Open Rack Standards (data center fabric external connectivity)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
