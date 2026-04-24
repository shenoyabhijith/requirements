# Requirement: REQ-INF-EXT-010
## Title
TLS Termination Throughput at Network Edge
## Requirement Statement
The external network edge **SHALL** support TLS 1.3 termination at a sustained rate of at least 300,000 new TLS handshakes per second and maintain ≥ 10 million concurrent TLS sessions without introducing more than 1 ms of added handshake latency at P99 under peak load.
## Rationale
All inference API traffic is TLS-encrypted. TLS handshake processing is computationally intensive and must scale with the new connection rate defined in REQ-INF-EXT-005. Offloading TLS termination to the network edge removes cryptographic processing overhead from inference serving infrastructure and allows GPU cycles to remain dedicated to model execution. Handshake latency added at the edge directly contributes to TTFT for new sessions and must remain within the latency budget defined in REQ-INF-EXT-004.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum TLS handshake rate | ≥ 300,000 new handshakes per second |
| Minimum concurrent TLS sessions | ≥ 10 million |
| Maximum added handshake latency | ≤ 1 ms at P99 |
| Required TLS version | TLS 1.3 minimum; TLS 1.2 permitted for legacy compatibility |
| Certificate management | Automated certificate rotation with zero-downtime re-keying |
## Compliance Criteria
1. **Full Compliance:** Edge sustains ≥ 300,000 TLS handshakes per second with ≥ 10 million concurrent sessions and ≤ 1 ms added handshake latency at P99, with TLS 1.3 support and automated certificate rotation.
2. **Partial Compliance:** Handshake rate between 150,000 and 300,000 per second, or concurrent sessions between 5 million and 10 million, or added latency between 1 ms and 3 ms.
3. **Non-Compliance:** Handshake rate below 150,000 per second, concurrent sessions below 5 million, TLS 1.3 not supported, or handshake latency exceeds 3 ms.
## Dependencies
- REQ-INF-EXT-005 (External Load Balancer Throughput and Connection Capacity)
- REQ-INF-EXT-004 (Time-to-First-Token Network Latency Contribution)
## References
- IETF RFC 8446 (TLS 1.3)
- IETF RFC 7627 (TLS Session Hash and Extended Master Secret Extension)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
