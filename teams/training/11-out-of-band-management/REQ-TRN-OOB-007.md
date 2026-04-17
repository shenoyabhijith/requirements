# Requirement: REQ-TRN-OOB-007

## Title

OOB Access Authentication and Authorization

## Requirement Statement

The out-of-band management infrastructure **SHALL** require multi-factor authentication for all administrative access to BMC interfaces and management switches, with access restricted to bastion hosts, management VRF isolation enforced, and full audit logging of all management sessions.

## Rationale

Training clusters process proprietary datasets and models whose integrity depends on secure management access. BMC interfaces provide hardware-level control including power cycling and firmware updates — if compromised, an attacker can disrupt long-running training jobs across thousands of GPUs or corrupt checkpoint data. Multi-factor authentication, bastion host access control, and management VRF isolation create defense-in-depth that protects the most privileged management interfaces from unauthorized access and provides a forensic audit trail for incident investigation.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Authentication | Multi-factor authentication (MFA) required for all OOB administrative access |
| Access path | All access via bastion host — no direct access to BMC or management switches |
| Network isolation | Management VRF isolation — management traffic in a dedicated routing instance |
| SSH authentication | Public-key authentication required; password-only SSH disabled |
| Audit logging | All management sessions logged with username, source IP, timestamp, commands executed, and duration |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates MFA-protected access via bastion hosts to all BMC and management switch interfaces. Management VRF isolation is enforced. SSH uses public-key authentication. All sessions are logged with full audit detail including commands executed.
2. **Partial Compliance:** Vendor requires MFA but allows some direct BMC access without bastion host, or management VRF is not implemented, or audit logging omits command-level detail.
3. **Non-Compliance:** Vendor does not require MFA for OOB access, or management traffic is not isolated in a dedicated VRF, or no bastion host architecture is implemented.

## Dependencies

- REQ-TRN-OOB-001
- REQ-TRN-SEC-004

## References

- NIST SP 800-63B — Digital Identity Guidelines: Authentication and Lifecycle Management
- NIST SP 800-53 Rev. 5 — IA-2 (Identification and Authentication)
- RFC 4364 — BGP/MPLS IP Virtual Private Networks (VRF)
- `research/topics/oob-management.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
