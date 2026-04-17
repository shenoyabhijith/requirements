# Requirement: REQ-TRN-OOB-005

## Title

Zero-Touch Provisioning for Training Nodes

## Requirement Statement

The out-of-band management infrastructure **SHALL** support zero-touch provisioning of GPU compute nodes and network switches using iPXE or UEFI HTTP Boot over HTTPS, completing automated node commissioning within 15 minutes per node with no manual per-device configuration.

## Rationale

Training clusters require bulk commissioning of hundreds or thousands of nodes during initial deployment and periodic hardware refreshes. Manual provisioning at this scale is operationally infeasible and introduces configuration inconsistencies that can cause training job failures. Automated zero-touch provisioning via the OOB network ensures consistent, validated configurations across all training nodes, reducing cluster stand-up time and minimizing the risk of misconfiguration-induced job stalls.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Boot protocol | iPXE or UEFI HTTP Boot (UEFI 2.5 or later) |
| Transport security | HTTPS — no unencrypted TFTP for production provisioning |
| Commissioning time | 15 minutes or less per node from power-on to operational state |
| Onboarding automation | DHCP-driven with no per-device manual configuration |
| Provisioning network | OOB management network — not the training data plane |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates zero-touch provisioning of GPU compute nodes and network switches via iPXE or UEFI HTTP Boot over HTTPS on the OOB network, with each node reaching operational state within 15 minutes of power-on and no manual per-device configuration.
2. **Partial Compliance:** Vendor supports ZTP but commissioning exceeds 15 minutes per node, or uses TFTP instead of HTTPS, or requires manual DHCP reservations per device.
3. **Non-Compliance:** Vendor requires manual OS installation or configuration on individual nodes, or provisioning relies on the training data-plane network.

## Dependencies

- REQ-TRN-OOB-001
- REQ-TRN-OOB-008

## References

- UEFI Specification 2.5+ (HTTP Boot)
- RFC 2131 (Dynamic Host Configuration Protocol (DHCPv4))
- RFC 8415 (Dynamic Host Configuration Protocol for IPv6 (DHCPv6))
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
