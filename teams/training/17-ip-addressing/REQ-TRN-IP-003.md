# Requirement: REQ-TRN-IP-003

## Title

Standard Subnet Sizing per Network Segment Type

## Requirement Statement

The network addressing plan **SHALL** define and apply consistent subnet sizes for each network segment type across both IPv4 and IPv6 address families where deployed, including point-to-point fabric links, switch loopback addresses, per-rack GPU compute node subnets, and dedicated subnets for management and storage networks.

## Rationale

Inconsistent subnet sizing across hundreds of racks leads to address waste, fragmentation, and automation failures when provisioning templates expect uniform block sizes. Standardized subnets allow deterministic address derivation from rack and pod identifiers, simplify route aggregation at tier boundaries, and reduce the probability of misconfiguration during expansion. For a training fabric serving 20,000 to 30,000 GPUs, subnet consistency directly enables the automation required at this scale.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fabric P2P link prefix length | IPv4: /31 per RFC 3021 or BGP unnumbered; IPv6: /127 per RFC 6164 or link-local |
| Switch loopback prefix length | IPv4: /32 per device; IPv6: /128 per device |
| Per-rack compute subnet | IPv4: /25 (126 hosts) or /26 (62 hosts); IPv6: /64 per rack; consistent across all racks |
| Management subnet | Dedicated block per rack; IPv4: minimum /27 (30 hosts); IPv6: /64 |
| Storage network subnet | Dedicated block per rack, sized to the number of storage-facing NICs |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor address plan specifies a uniform prefix length for each segment type; all racks use the same compute subnet size; fabric links use /31 or BGP unnumbered; loopbacks use /32; management and storage segments have dedicated, consistently sized subnets.
2. **Partial Compliance:** Vendor defines standard sizes for most segment types but uses inconsistent sizing for one or more segments, or does not separate management and storage into dedicated subnets.
3. **Non-Compliance:** Vendor does not define standard subnet sizes per segment type, or uses variable-length subnets across racks without justification.

## Dependencies

- REQ-TRN-IP-001

## References

- RFC 3021 — Using 31-Bit Prefixes on IPv4 Point-to-Point Links
- RFC 6164 — Using 127-Bit IPv6 Prefixes on Inter-Router Links
- RFC 1918 — Address Allocation for Private Internets
- RFC 4193 — Unique Local IPv6 Unicast Addresses
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
