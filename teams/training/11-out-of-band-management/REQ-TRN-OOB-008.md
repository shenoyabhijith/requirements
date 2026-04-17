# Requirement: REQ-TRN-OOB-008

## Title

DHCP and DNS Scale for Training Cluster

## Requirement Statement

The out-of-band management infrastructure **SHALL** provide DHCP and DNS services supporting at least 25,000 concurrent address leases with redundant hot-standby DHCP servers and forward and reverse DNS resolution for all BMC and management endpoints in the training cluster.

## Rationale

Training cluster provisioning and recovery operations depend on reliable DHCP and DNS on the management network. During cluster-wide events such as firmware updates with BMC reboots, thousands of BMCs simultaneously request DHCP leases. If DHCP or DNS services are undersized or non-redundant, nodes fail to obtain addresses and become unreachable, delaying bulk provisioning and extending the time before training jobs can resume. Hot-standby DHCP with capacity headroom above the node count ensures management network reliability during peak demand.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Training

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


1. **Full Compliance:** Vendor provides DHCP supporting 25,000+ concurrent leases with hot-standby failover within 30 seconds, and DNS with forward and reverse records for all management endpoints. Services run on the OOB management network.
2. **Partial Compliance:** Vendor provides DHCP at the required scale but without hot-standby redundancy, or DNS lacks reverse records, or failover exceeds 30 seconds.
3. **Non-Compliance:** Vendor does not provide dedicated DHCP/DNS for the management network, or capacity is insufficient for the training cluster endpoint count.

## Dependencies

- REQ-TRN-OOB-001

## References

- RFC 2131 (Dynamic Host Configuration Protocol (DHCPv4))
- RFC 8415 (Dynamic Host Configuration Protocol for IPv6 (DHCPv6))
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
