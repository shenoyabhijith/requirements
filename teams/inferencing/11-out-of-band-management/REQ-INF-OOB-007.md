# Requirement: REQ-INF-OOB-007

## Title

OOB Access Security Controls

## Requirement Statement

The out-of-band management infrastructure **SHALL** require multi-factor authentication for all administrative access to BMC interfaces and management switches, with access restricted to bastion or jump hosts and no direct internet exposure of any BMC or management port.

## Rationale

BMC interfaces provide full hardware control including power cycling, firmware flashing, and console access. If BMC ports are exposed to the internet or accessible without strong authentication, an attacker can take complete control of GPU compute nodes, disrupting inferencing services or exfiltrating model data. Multi-factor authentication via bastion hosts creates a controlled, auditable entry point that limits the attack surface of the most privileged management interfaces in the cluster.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Authentication | Multi-factor authentication (MFA) required for all OOB administrative access |
| Access path | All access via bastion or jump host — no direct access to BMC or management switches |
| Internet exposure | Zero BMC or management ports reachable from the internet |
| SSH authentication | Public-key authentication required; password-only SSH disabled |
| Audit logging | All management access sessions logged with username, source IP, timestamp, and duration |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates MFA-protected access to all BMC and management switch interfaces via bastion hosts. No BMC or management port is internet-reachable. SSH uses public-key authentication. All access sessions are logged with full audit trail.
2. **Partial Compliance:** Vendor requires MFA but allows some direct BMC access without a bastion host, or SSH password authentication is permitted as a fallback, or audit logging is incomplete.
3. **Non-Compliance:** Vendor does not require MFA for BMC access, or BMC ports are internet-reachable, or no bastion host architecture is implemented.

## Dependencies

- REQ-INF-OOB-001
- REQ-INF-SEC-004

## References

- NIST SP 800-63B — Digital Identity Guidelines: Authentication and Lifecycle Management
- NIST SP 800-53 Rev. 5 — IA-2 (Identification and Authentication)
- `research/topics/oob-management.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
