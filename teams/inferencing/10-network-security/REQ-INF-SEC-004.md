# Requirement: REQ-INF-SEC-004

## Title

Centralized AAA for Network Device Access

## Requirement Statement

The network infrastructure **SHALL** use TACACS+ (RFC 8907) with TLS 1.3 transport (RFC 9887) for centralized authentication, authorization, and accounting on all network switches, with per-command authorization and a complete audit trail of all administrative actions.

## Rationale

Inferencing clusters contain hundreds of switches that serve multi-tenant production traffic. Decentralized or local-only authentication creates inconsistent access policies, makes credential rotation operationally infeasible at scale, and eliminates audit visibility. Centralized TACACS+ with per-command authorization ensures that every administrative action on every switch is authenticated against a central directory, authorized based on role, and logged for forensic analysis, protecting multi-tenant inferencing services from unauthorized configuration changes.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| AAA protocol | TACACS+ per RFC 8907 |
| Transport security | TLS 1.3 per RFC 9887 |
| Authorization granularity | Per-command authorization |
| Audit logging | 100% of administrative commands logged with username, timestamp, source IP, and command text |
| Redundancy | Minimum of 2 geographically separated TACACS+ servers |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates TACACS+ with TLS 1.3 transport on all network switches, with per-command authorization enforced and audit logs capturing all administrative actions including username, timestamp, source IP, and full command text. Redundant TACACS+ servers are included.
2. **Partial Compliance:** Vendor supports TACACS+ but without TLS 1.3 transport, or per-command authorization is not available (authentication-only mode), or audit logging is incomplete.
3. **Non-Compliance:** Vendor relies on local authentication only, or uses RADIUS without per-command authorization capability for network device management.

## Dependencies

- None

## References

- RFC 8907 — The TACACS+ Protocol
- RFC 9887 — TACACS+ over TLS 1.3
- NIST SP 800-53 Rev. 5 — AC-2 (Account Management), AU-2 (Audit Events)
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
