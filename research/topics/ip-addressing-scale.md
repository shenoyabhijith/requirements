# Topic Brief: IP Addressing and IPAM at Scale

## Why It Matters

A 150,000+ GPU cluster consumes 500,000–600,000 IP addresses across compute,
storage, management, and fabric infrastructure. Without a structured addressing
hierarchy and automated IPAM, address conflicts, exhaustion, and provisioning
errors become routine operational failures.

## Core Design Elements

- Tiered address allocation: loopbacks (/32 per switch), fabric P2P links
  (/31 per link or BGP unnumbered), per-rack server subnets (/25 or /26),
  management OOB, and storage networks each get dedicated blocks
- BGP unnumbered (IPv6 link-local peering for IPv4 NLRI) eliminates /31
  allocation on every fabric link — dramatically simplifies IPAM at scale
- Hierarchical addressing pattern encodes pod, rack, and function into the
  address structure (e.g., 10.{pod}.{rack}.{host})
- IPv4: RFC 1918 10.0.0.0/8 provides ~16.7M addresses; allocate a /12 or /11
  with growth headroom
- IPv6: /48 per datacenter provides effectively unlimited space; emerging best
  practice for new builds
- IPAM tools (e.g., NetBox) provide API-driven allocation with audit trails,
  reconciliation against actual state (ARP/ND tables, DHCP leases), and
  integration with automation pipelines

## Requirement Angles Students Can Write

- address hierarchy design reflecting pod, rack, rail, and function boundaries
- IPv4 and/or IPv6 support requirements
- BGP unnumbered support to eliminate P2P address management
- IPAM system integration with provisioning automation (API-driven allocation)
- reserved address space for future growth
- subnet sizing standards per network segment type
- address reconciliation and conflict detection capability

## Common Mistakes

- allocating addresses ad hoc without a hierarchical plan — causes fragmentation
  and renumbering pain at scale
- ignoring BGP unnumbered, which eliminates thousands of /31 allocations
- planning only for current scale without growth headroom
- treating IPAM as a spreadsheet exercise instead of an automated, API-driven
  system

## Categories Most Affected

- `17-ip-addressing`
- `05-routing-protocols`
- `16-network-automation`
- `11-out-of-band-management`

## Standards and References

- RFC 7938 (BGP for large-scale data centers, includes addressing guidance)
- RFC 3021 (31-bit prefixes on IPv4 P2P links)
- RFC 1918 (private IPv4 address allocation)
- RFC 4193 (unique local IPv6 addresses)
- RFC 6164 (127-bit IPv6 prefixes on inter-router links)
- RFC 8200 (IPv6 specification)
