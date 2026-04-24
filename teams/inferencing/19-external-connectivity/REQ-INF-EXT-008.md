# Requirement: REQ-INF-EXT-008
## Title
DDoS Scrubbing and Inferencing Path Protection
## Requirement Statement
The external network **SHALL** provide inline or on-demand DDoS mitigation capable of absorbing volumetric attack traffic up to 3 Tbps without reducing legitimate inference request throughput by more than 2%, with automated attack detection and mitigation activation within 15 seconds.
## Rationale
Inferencing endpoints are publicly accessible and present a higher-profile DDoS target than internal training infrastructure. A volumetric attack saturating inference uplinks directly disrupts live user sessions and constitutes a production outage. The 2% clean-traffic impact threshold is stricter than for training given the real-time nature of inference traffic, and the 15-second activation bound is tighter to limit the blast radius of an attack on interactive user sessions before mitigation engages.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Mitigation capacity | ≥ 3 Tbps volumetric attack absorption |
| Clean traffic throughput impact | ≤ 2% degradation during active mitigation |
| Activation time | ≤ 15 seconds from attack detection to mitigation active |
| Detection method | Automated anomaly detection — no manual trigger permitted |
| Test duration | Minimum 10 minutes under simulated attack at full mitigation capacity |
## Compliance Criteria
1. **Full Compliance:** Mitigation absorbs ≥ 3 Tbps with ≤ 2% clean traffic impact, activating automatically within 15 seconds, verified over a 10-minute test.
2. **Partial Compliance:** Mitigation capacity between 1 Tbps and 3 Tbps, activation requires manual trigger, or clean traffic impact between 2% and 10%.
3. **Non-Compliance:** No DDoS mitigation offered, mitigation capacity below 1 Tbps, or clean traffic impact exceeds 10%.
## Dependencies
- REQ-INF-EXT-001 (Inferencing Endpoint External Network Uplink Redundancy)
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
## References
- IETF RFC 8811 (DDoS Open Threat Signaling Architecture)
- M3AAWG Best Current Practices for DDoS Mitigation

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
