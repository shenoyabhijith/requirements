# Requirement: REQ-INF-SEC-006

## Title

Automated TLS Certificate Lifecycle Management

## Requirement Statement

The network infrastructure **SHOULD** support automated TLS certificate provisioning, renewal, and revocation for all switch management interfaces and control-plane sessions, with certificate validity periods not exceeding 90 days and automated renewal via ACME or an equivalent protocol.

## Rationale

Inferencing clusters contain hundreds of switches with management interfaces and control-plane sessions that rely on TLS for confidentiality and integrity. Manual certificate management at this scale is error-prone and leads to expired certificates that cause management outages or fallback to unencrypted channels. Automated certificate lifecycle management with 90-day rotation limits the exposure window for compromised keys and aligns with industry best practices moving toward shorter certificate validity periods.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Inferencing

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


1. **Full Compliance:** Vendor demonstrates automated TLS certificate provisioning and renewal via ACME or equivalent on all switch management interfaces and control-plane sessions, with 90-day maximum validity and automated renewal. Certificate revocation takes effect within 4 hours.
2. **Partial Compliance:** Vendor supports automated certificate management but with validity periods exceeding 90 days, or revocation response time exceeds 4 hours, or automation is limited to management interfaces only (no control-plane coverage).
3. **Non-Compliance:** Vendor requires manual certificate installation on individual switches, or does not support automated certificate renewal.

## Dependencies

- REQ-INF-SEC-004

## References

- RFC 8555 (Automatic Certificate Management Environment (ACME))
- RFC 8446 (Transport Layer Security (TLS) Protocol Version 1.3)
- NIST SP 800-57 (Recommendation for Key Management (cryptoperiods))
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
