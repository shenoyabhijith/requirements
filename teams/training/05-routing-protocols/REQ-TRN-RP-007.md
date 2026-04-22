# Requirement: REQ-TRN-RP-007
## Title
Routing Protocol Authentication
## Requirement Statement
All IS-IS adjacencies and BGP sessions within the training fabric **SHALL** be authenticated using HMAC-SHA-256 or stronger cryptographic authentication, with no MD5-authenticated or unauthenticated routing sessions permitted anywhere in the training routing domain.
## Rationale
A 20,000-GPU training cluster represents a high-value target for adversarial route injection attacks. An unauthenticated IS-IS adjacency or BGP session can be hijacked by a compromised server on the same Layer 2 segment, enabling an attacker to inject false routes that redirect training traffic to unintended destinations or create black holes that disrupt collective communication. MD5 authentication is no longer considered cryptographically adequate for protecting routing sessions against determined adversaries. HMAC-SHA-256 provides strong authentication without significant performance overhead on modern routing hardware.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| IS-IS authentication | HMAC-SHA-256 per RFC 5310 on all IS-IS PDUs |
| BGP session authentication | TCP-AO (RFC 5925) preferred; MD5 (RFC 2385) not permitted |
| Key rotation | Cryptographic key rotation supported without session reset |
| Unauthenticated session prohibition | Zero unauthenticated IS-IS adjacencies or BGP sessions permitted |
| Audit requirement | Vendor must provide per-session authentication status report |
## Compliance Criteria
1. **Full Compliance:** HMAC-SHA-256 on all IS-IS adjacencies, TCP-AO on all BGP sessions, key rotation without session reset supported, zero unauthenticated sessions, audit report available.
2. **Partial Compliance:** Authentication present but using weaker algorithms on a subset of sessions, or key rotation requires session reset, or audit reporting not available.
3. **Non-Compliance:** MD5 used for BGP authentication, any unauthenticated IS-IS adjacency or BGP session exists, or authentication not supported on one or more platforms.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RP-004 (BGP Underlay and Overlay Routing Architecture)
## References
- IETF RFC 5310 (IS-IS Generic Cryptographic Authentication)
- IETF RFC 5925 (The TCP Authentication Option)
- IETF RFC 7454 (BGP Operations and Security)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
