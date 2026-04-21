# Requirement: REQ-TRN-AUTO-001

## Title

Zero-Touch Provisioning for Leaf Switch Rack Expansion

## Requirement Statement

New leaf switches in the backend training fabric **SHALL** reach full production configuration through zero-touch provisioning within 30 minutes of power-on, using DHCP-provided boot parameters and secure HTTP or iPXE image retrieval over the out-of-band management network, without requiring any manual console or command-line intervention.

## Rationale

Training clusters scale in multi-rack waves where dozens to hundreds of new leaf switches are commissioned together, and any provisioning step that requires manual console access does not scale to that volume. Bounding provisioning time also bounds how long newly-installed rack capacity sits idle before it can join production training jobs, which is a direct cost in deferred GPU utilization. Requiring secure image retrieval (HTTP with TLS or iPXE with Digest authentication) prevents supply-chain attacks against the boot path.

## Category

- **Domain:** Network Automation
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Provisioning mechanism | Zero-touch provisioning via DHCP (RFC 2131 / RFC 8415) and secure HTTP boot or iPXE |
| Boot transport security | HTTPS with TLS for image retrieval; plain TFTP is non-compliant |
| Time from power-on to production | 30 minutes or less for a single leaf switch under normal conditions |
| Network dependency | Provisioning operates exclusively over the out-of-band management network |
| Coverage | 100% of leaf switch models deployed in the backend training fabric |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a new leaf switch booting from factory defaults, retrieving its image and configuration over HTTPS or iPXE via the out-of-band network, and reaching full production state within 30 minutes with no manual intervention.
2. **Partial Compliance:** Vendor provides zero-touch provisioning but provisioning time exceeds 30 minutes, relies on insecure TFTP-only boot, or requires a manual confirmation step during the process.
3. **Non-Compliance:** Vendor requires manual console access or per-device command-line configuration to commission a new leaf switch.

## Dependencies

- None

## References

- RFC 2131 (DHCPv4)
- RFC 8415 (DHCPv6)
- UEFI Specification 2.5 or later (HTTP Boot)
- iPXE open-source boot firmware
- `research/topics/network-automation-intent.md`
- `research/topics/oob-management.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
