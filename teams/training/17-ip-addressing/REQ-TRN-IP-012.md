# Requirement: REQ-TRN-IP-012

## Title

DHCP and DNS Services for Fabric Management Interfaces

## Requirement Statement

The addressing plan **SHALL** define DHCP and DNS services for fabric management interfaces, with all network device management IPs assigned via DHCP with static reservations and forward/reverse DNS records maintained for 100% of network devices.

## Rationale

At 20,000-GPU scale, the fabric contains thousands of switches, each with a management interface that needs an IP address and a hostname. Manual IP assignment is error-prone and unscalable; DHCP with static reservations ensures deterministic addressing while automating provisioning. DNS records enable operators to reference devices by hostname rather than IP address, simplifying troubleshooting, log analysis, and automation scripts. Without DNS, every operational tool must maintain its own device-to-IP mapping, creating inconsistency and maintenance burden.

## Category

- **Domain:** IP Addressing
- **Priority:** Medium
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| DHCP deployment | Redundant DHCP servers (minimum 2) for management network |
| IP assignment method | DHCP with static MAC-to-IP reservations for all network devices |
| DNS records | Forward (A/AAAA) and reverse (PTR) records for 100% of network devices |
| Naming convention | Documented hostname convention encoding device role, location, and identifier (e.g., leaf-pod01-rack03-sw01) |
| DHCP lease management | Static reservations; no dynamic leases for network infrastructure |
| DNS update | Records updated automatically or within 24 hours of device provisioning or replacement |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Redundant DHCP with static reservations for all devices; forward and reverse DNS for 100% of devices; documented naming convention; records updated within 24 hours of changes.
2. **Partial Compliance:** DHCP is deployed but without static reservations, or DNS covers less than 100% of devices, or naming convention is not documented.
3. **Non-Compliance:** Management IPs are manually assigned without DHCP, or no DNS records exist for network devices.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-004

## References

- RFC 2131 (Dynamic Host Configuration Protocol (DHCP))
- RFC 1035 (Domain Names — Implementation and Specification)
- `research/topics/ip-addressing-scale.md`
- `research/topics/oob-management.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
