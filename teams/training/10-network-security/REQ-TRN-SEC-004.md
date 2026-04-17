# Requirement: REQ-TRN-SEC-004

## Title

Centralized AAA with Per-Command Authorization

## Requirement Statement

The network infrastructure **SHALL** use TACACS+ (RFC 8907) with TLS 1.3 transport (RFC 9887) for centralized authentication, authorization, and accounting on all network switches, with per-command authorization and complete audit logging of all administrative actions correlated with operator identity.

## Rationale

Training clusters run long-duration jobs where an unauthorized or erroneous configuration change to a single switch can disrupt collective operations across thousands of GPUs, extending job completion time by hours or days. Centralized TACACS+ with per-command authorization prevents unauthorized configuration changes, enforces role-based access for different operator tiers, and provides a forensic audit trail that links every switch configuration change to a specific operator, supporting root-cause analysis when training job disruptions occur.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| AAA protocol | TACACS+ per RFC 8907 |
| Transport security | TLS 1.3 per RFC 9887 |
| Authorization granularity | Per-command authorization with role-based access tiers |
| Audit logging | 100% of administrative commands logged with username, timestamp, source IP, and command text |
| Redundancy | Minimum of 2 geographically separated TACACS+ servers |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates TACACS+ with TLS 1.3 on all network switches, per-command authorization with role-based tiers, and audit logs capturing username, timestamp, source IP, and full command text for every administrative action. Redundant TACACS+ servers are deployed.
2. **Partial Compliance:** Vendor supports TACACS+ but without TLS 1.3 transport, or per-command authorization is unavailable, or audit logging omits command text or operator identity.
3. **Non-Compliance:** Vendor relies on local authentication only, or uses RADIUS without per-command authorization for network device management.

## Dependencies

- None

## References

- RFC 8907 (The TACACS+ Protocol)
- RFC 9887 (TACACS+ over TLS 1.3)
- NIST SP 800-53 Rev. 5 (AC-2 (Account Management), AU-2 (Audit Events))
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
