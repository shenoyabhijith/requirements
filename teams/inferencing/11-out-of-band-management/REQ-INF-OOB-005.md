# Requirement: REQ-INF-OOB-005

## Title

Zero-Touch Provisioning via OOB Network

## Requirement Statement

The out-of-band management infrastructure **SHALL** support zero-touch provisioning of GPU compute nodes and network switches using iPXE or UEFI HTTP Boot over HTTPS, with DHCP-based automated onboarding requiring no manual configuration per device.

## Rationale

Inferencing clusters must rapidly replace failed nodes to maintain serving availability. Manual provisioning of individual nodes does not scale to 20,000 endpoints and introduces configuration drift. Zero-touch provisioning via the OOB network enables automated, consistent node onboarding with cryptographic transport security, reducing node replacement time and ensuring that every provisioned node matches the validated configuration baseline.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Boot protocol | iPXE or UEFI HTTP Boot (UEFI 2.5 or later) |
| Transport security | HTTPS — no unencrypted TFTP for production provisioning |
| Onboarding automation | DHCP-driven with no per-device manual configuration |
| Scope | GPU compute nodes and network switches |
| Provisioning network | OOB management network — not the production data plane |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates zero-touch provisioning of both GPU compute nodes and network switches via iPXE or UEFI HTTP Boot over HTTPS on the OOB management network. DHCP assigns boot parameters automatically with no manual per-device configuration.
2. **Partial Compliance:** Vendor supports ZTP for network switches but not GPU compute nodes, or uses TFTP instead of HTTPS for boot image transfer, or requires manual DHCP reservation per device.
3. **Non-Compliance:** Vendor requires manual OS installation or configuration on individual devices, or provisioning relies on the production data-plane network.

## Dependencies

- REQ-INF-OOB-001
- REQ-INF-OOB-008

## References

- UEFI Specification 2.5+ — HTTP Boot
- RFC 2131 — Dynamic Host Configuration Protocol (DHCPv4)
- RFC 8415 — Dynamic Host Configuration Protocol for IPv6 (DHCPv6)
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
