# Requirement: REQ-TRN-IP-011

## Title

Multicast Address Allocation

## Requirement Statement

The addressing plan **SHALL** allocate dedicated multicast address ranges for each network domain (training backend, storage, management, and service discovery) if multicast is used for collective operations or infrastructure services.

## Rationale

Multicast traffic in a 20,000 to 30,000 GPU training fabric can include IGMP/MLD-based service discovery, storage cluster heartbeats, and potentially multicast-based collective operations. If multicast groups from different domains share the same address ranges, a misconfigured join or a forwarding loop in one domain can flood traffic into another, disrupting training jobs or overwhelming management services. Dedicated multicast ranges per domain enable scoped filtering at domain boundaries and simplify troubleshooting when multicast-related issues arise.

## Category

- **Domain:** IP Addressing
- **Priority:** Medium
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| IPv4 multicast range | Dedicated block within 239.0.0.0/8 (administratively scoped) per domain |
| IPv6 multicast range | Dedicated block within ff00::/8 with appropriate scope per domain |
| Domain separation | Non-overlapping multicast ranges for training, storage, management, and service discovery |
| Documentation | Each allocated multicast range mapped to its domain and purpose |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor address plan allocates dedicated, non-overlapping multicast address ranges for each network domain where multicast is deployed; ranges are documented with their domain and purpose; boundary filtering prevents multicast leaking between domains.
2. **Partial Compliance:** Vendor allocates multicast ranges but does not separate them by domain, or documentation does not map ranges to specific domains and purposes.
3. **Non-Compliance:** Vendor does not allocate dedicated multicast ranges, or multicast addressing is undefined when multicast services are part of the design.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-007

## References

- RFC 5771 — IANA Guidelines for IPv4 Multicast Address Assignments
- RFC 4291 — IP Version 6 Addressing Architecture (Section 2.7, Multicast Addresses)
- RFC 2365 — Administratively Scoped IP Multicast
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
