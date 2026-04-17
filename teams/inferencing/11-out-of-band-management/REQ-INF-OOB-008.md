# Requirement: REQ-INF-OOB-008

## Title

DHCP and DNS Infrastructure Scale

## Requirement Statement

The out-of-band management infrastructure **SHALL** provide DHCP and DNS services supporting at least 25,000 concurrent address leases with redundant hot-standby DHCP servers and forward and reverse DNS resolution for all BMC and management endpoints.

## Rationale

Inferencing clusters with 20,000 GPU compute nodes plus network switches and management appliances require reliable IP address assignment and name resolution on the management network. DHCP or DNS failure during a fleet-wide reboot or provisioning event can leave hundreds of nodes unreachable, delaying recovery and disrupting automated management workflows. Redundant DHCP with hot-standby failover and comprehensive DNS coverage ensures that management network operations remain functional during large-scale events.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| DHCP lease capacity | Minimum of 25,000 concurrent leases |
| DHCP redundancy | Hot-standby DHCP server pair with automatic failover |
| DNS coverage | Forward and reverse DNS for all BMC, management switch, and management service endpoints |
| DNS record count | Support for at least 25,000 A/AAAA and PTR records |
| Failover time | DHCP failover within 30 seconds of primary server failure |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides DHCP infrastructure supporting 25,000+ concurrent leases with hot-standby failover within 30 seconds, and DNS with forward and reverse records for all management endpoints. Both services are hosted on the OOB management network.
2. **Partial Compliance:** Vendor provides DHCP at the required scale but without hot-standby redundancy, or DNS covers only forward resolution without reverse records, or failover exceeds 30 seconds.
3. **Non-Compliance:** Vendor does not provide dedicated DHCP/DNS for the management network, or DHCP capacity is insufficient for the endpoint count.

## Dependencies

- REQ-INF-OOB-001

## References

- RFC 2131 — Dynamic Host Configuration Protocol (DHCPv4)
- RFC 8415 — Dynamic Host Configuration Protocol for IPv6 (DHCPv6)
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
