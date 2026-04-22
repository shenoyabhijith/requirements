# Requirement: REQ-TRN-EXT-006
## Title
BGP Route Convergence Time
## Requirement Statement
The external BGP peering configuration **SHALL** achieve full route convergence within 30 seconds following any single peer failure or planned maintenance event, with BFD enabled on all external BGP sessions.
## Rationale
Training workloads depend on stable external routing to maintain dataset pipeline continuity. Slow BGP convergence after peer failure results in black-holed traffic and stalled ingestion pipelines. A 30-second convergence bound limits the maximum data loading interruption to a window that in-flight TCP sessions can survive without triggering application-level timeouts. Without BFD, BGP hold-timer expiry alone may take up to 90 seconds to detect a peer failure.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum convergence time | ≤ 30 seconds from failure detection to full route convergence |
| Trigger events | Peer link failure, planned peer withdrawal |
| BFD requirement | Mandatory on all external BGP sessions |
| Verification method | Route table polling during induced peer failure under load |
## Compliance Criteria
1. **Full Compliance:** Full route convergence within 30 seconds with BFD enabled on all external BGP sessions, verified via induced failure test.
2. **Partial Compliance:** Convergence between 30 and 120 seconds, or BFD absent on one or more BGP sessions.
3. **Non-Compliance:** Convergence exceeds 120 seconds, or BFD is not supported on external BGP sessions.
## Dependencies
- REQ-TRN-EXT-001 (External Network Uplink Redundancy)
## References
- IETF RFC 5880 (Bidirectional Forwarding Detection)
- IETF RFC 4271 (A Border Gateway Protocol 4)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
