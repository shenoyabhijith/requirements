# Requirement: REQ-INF-RT-007
## Title
Routing Protocol Authentication for Inference Fabric
## Requirement Statement
All IS-IS adjacencies and BGP sessions within the inference fabric **SHALL** be authenticated using HMAC-SHA-256 or stronger cryptographic authentication, with no MD5-authenticated or unauthenticated routing sessions permitted anywhere in the inferencing routing domain.
## Rationale
Inference clusters expose API endpoints to external clients, making them a higher-value target for adversarial route injection than internal training infrastructure. A compromised inference worker or container with access to the same Layer 2 segment as a router could inject false IS-IS or BGP routes to redirect inference API traffic, intercept model outputs, or create routing black holes that disrupt service availability. HMAC-SHA-256 provides cryptographically strong per-PDU authentication that prevents route injection without the key material, which must not be accessible to workload processes.
## Category
- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| IS-IS authentication | HMAC-SHA-256 per RFC 5310 on all IS-IS PDUs |
| BGP session authentication | TCP-AO (RFC 5925) preferred; MD5 (RFC 2385) not permitted |
| Key rotation | Cryptographic key rotation supported without session reset |
| Unauthenticated session prohibition | Zero unauthenticated IS-IS adjacencies or BGP sessions permitted |
| Audit requirement | Vendor must provide per-session authentication status report on demand |
## Compliance Criteria
1. **Full Compliance:** HMAC-SHA-256 on all IS-IS adjacencies, TCP-AO on all BGP sessions, key rotation without session reset supported, zero unauthenticated sessions, audit report available on demand.
2. **Partial Compliance:** Authentication present but using weaker algorithms on a subset of sessions, or key rotation requires session reset, or audit reporting not available.
3. **Non-Compliance:** MD5 used for BGP authentication, any unauthenticated IS-IS adjacency or BGP session exists, or authentication not supported on one or more platforms.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-004 (BGP Underlay and Overlay Routing Architecture for Inferencing)
## References
- IETF RFC 5310 (IS-IS Generic Cryptographic Authentication)
- IETF RFC 5925 (The TCP Authentication Option)
- IETF RFC 7454 (BGP Operations and Security)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
