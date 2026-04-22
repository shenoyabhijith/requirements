# Requirement: REQ-INF-IP-001

## Title

Service VIP and Anycast Address Allocation for Inference Endpoints

## Requirement Statement

The IP addressing plan **SHALL** allocate dedicated address blocks for service virtual IP (VIP) addresses and anycast addresses used by inference API endpoints, load balancers, and shared infrastructure services, with a minimum capacity of 1,000 VIP addresses.

## Rationale

Inferencing services expose API endpoints to clients through virtual IP addresses that float across multiple backend GPU compute nodes for load balancing and high availability. These VIPs must be allocated from dedicated, well-known blocks so that firewall rules, DNS records, monitoring, and client configurations can reference stable addresses independent of the underlying GPU compute node placement. Without dedicated VIP address space, service addresses are mixed with infrastructure addresses, complicating security policy enforcement and making it difficult to distinguish client-facing traffic from internal fabric traffic.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| VIP address capacity | Minimum 1,000 VIP addresses in dedicated blocks |
| Anycast service addresses | Dedicated block for infrastructure anycast (DNS, NTP, syslog) |
| Address block separation | VIP and anycast blocks non-overlapping with compute, management, and fabric address space |
| Dual-stack support | VIP blocks allocated in both IPv4 and IPv6 where required |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor address plan includes dedicated, non-overlapping blocks for at least 1,000 service VIP addresses and infrastructure anycast addresses; blocks are documented with their purpose; both IPv4 and IPv6 VIP blocks are allocated where dual-stack is required.
2. **Partial Compliance:** Vendor allocates VIP addresses but from shared blocks that overlap with compute or management space, or capacity is less than 1,000 VIPs.
3. **Non-Compliance:** Vendor does not allocate dedicated address blocks for service VIPs, or VIP addresses are assigned ad-hoc from general compute subnets.

## Dependencies

- None

## References

- RFC 1918 (Address Allocation for Private Internets)
- RFC 4291 (IP Version 6 Addressing Architecture)
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
