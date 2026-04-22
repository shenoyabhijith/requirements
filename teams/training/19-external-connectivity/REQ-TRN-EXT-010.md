# Requirement: REQ-TRN-EXT-010
## Title
DDoS Scrubbing and Ingestion Path Protection
## Requirement Statement
The external network **SHALL** provide inline or on-demand DDoS mitigation capable of absorbing volumetric attack traffic up to 5 Tbps without reducing legitimate ingestion throughput by more than 5% during active mitigation, with automated attack detection and mitigation activation within 30 seconds.
## Rationale
A high-profile AI training cluster presents an attractive target for volumetric denial-of-service attacks. Unscrubbed attack traffic saturating external uplinks halts dataset loading and idles GPUs, with recovery requiring manual intervention and pipeline restart. Mitigation must activate automatically and absorb attack volume upstream of the ingestion path to preserve clean-traffic throughput without operator action during active training runs.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Mitigation capacity | ≥ 5 Tbps volumetric attack absorption |
| Clean traffic throughput impact | ≤ 5% degradation during active mitigation |
| Activation time | ≤ 30 seconds from attack detection to mitigation active |
| Detection method | Automated anomaly detection — no manual trigger permitted |
| Test duration | Minimum 10 minutes under simulated attack at full mitigation capacity |
## Compliance Criteria
1. **Full Compliance:** Inline or on-demand mitigation absorbs ≥ 5 Tbps with ≤ 5% clean traffic impact, activating automatically within 30 seconds, verified over a 10-minute test.
2. **Partial Compliance:** Mitigation capacity between 1 Tbps and 5 Tbps, activation requires manual trigger, or clean traffic impact between 5% and 15%.
3. **Non-Compliance:** No DDoS mitigation is offered, mitigation capacity is below 1 Tbps, or clean traffic impact exceeds 15%.
## Dependencies
- REQ-TRN-EXT-004 
- REQ-TRN-EXT-001 
## References
- IETF RFC 8811 (DDoS Open Threat Signaling Architecture)
- M3AAWG Best Current Practices for DDoS Mitigation

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
