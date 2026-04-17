# Requirement: REQ-TRN-SEC-006

## Title

Automated TLS Certificate Lifecycle Management

## Requirement Statement

The network infrastructure **SHOULD** support automated TLS certificate provisioning, renewal, and revocation for all switch management interfaces and control-plane sessions, with certificate validity periods not exceeding 90 days, automated renewal, and certificate revocation effective within 4 hours.

## Rationale

Training clusters contain hundreds of switches whose management and control-plane sessions must be secured with TLS. A single expired certificate on a spine switch can disrupt telemetry collection, routing protocol adjacencies, or management access during a critical phase of a long-running training job. Automated certificate lifecycle management with short rotation intervals reduces the risk of expired or compromised certificates disrupting training operations and limits the window of exposure for any compromised key material.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum certificate validity | 90 days |
| Renewal protocol | ACME (RFC 8555) or equivalent automated protocol |
| Renewal trigger | Automated renewal initiated at least 30 days before expiration |
| Scope | All switch management interfaces (HTTPS, SSH) and control-plane sessions (gNMI, gRPC) |
| Revocation response | Certificate revocation effective within 4 hours of issuance |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates automated TLS certificate provisioning and renewal via ACME or equivalent on all switches, with 90-day maximum validity and revocation within 4 hours. Both management and control-plane sessions are covered.
2. **Partial Compliance:** Vendor supports automated certificate management but with validity periods exceeding 90 days, or revocation exceeds 4 hours, or only management interfaces are covered without control-plane sessions.
3. **Non-Compliance:** Vendor requires manual certificate installation, or does not support automated certificate renewal at scale.

## Dependencies

- REQ-TRN-SEC-004

## References

- RFC 8555 — Automatic Certificate Management Environment (ACME)
- RFC 8446 — Transport Layer Security (TLS) Protocol Version 1.3
- NIST SP 800-57 — Recommendation for Key Management (cryptoperiods)
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
