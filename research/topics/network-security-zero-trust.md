# Topic Brief: Network Security and Zero Trust for AI Clusters

## Why It Matters

AI clusters generate massive east-west traffic between GPUs, storage, and control
planes. Traditional perimeter security is insufficient — a compromised node can
access thousands of GPU peers. Multi-tenant clusters add isolation requirements
between teams, jobs, and data sets.

## Core Design Elements

- Microsegmentation enforced at the NIC/DPU level (L4 firewalls on SmartNICs)
  limits lateral movement without host CPU involvement
- Zero trust per NIST SP 800-207: no implicit trust based on network location;
  every access request is authenticated and authorized per session
- MACsec (IEEE 802.1AE) provides hop-by-hop L2 encryption at line rate with
  sub-microsecond added latency — preferred within the backend fabric
- IPsec or WireGuard for traffic crossing L3 boundaries or WAN links; DPU
  offload avoids CPU overhead
- Management plane hardening: SSH with public key auth, TACACS+/RADIUS for
  centralized AAA, dedicated management VRF, audit logging of all config changes
- Multi-tenant isolation: VRF-based separation, VXLAN with per-tenant VNIs,
  NVIDIA MIG for GPU partitioning, DPU-enforced tenant boundaries

## Key Technical Thresholds (Verified 2025-2026)

### MACsec Performance
- Line-rate MACsec is achievable at 400G and 800G on current-generation switch
  ASICs (silicon IP available since ~2023)
- Latency overhead: ~100-200 ns per hop (ingress + egress combined)
- Frame overhead: 32 bytes per frame (16-byte SecTAG + 16-byte ICV)
- Cipher suites: GCM-AES-128 and GCM-AES-256 per IEEE 802.1AEcg-2017

### AAA Protocols
- TACACS+: RFC 8907 (September 2020) — separates authentication, authorization,
  and accounting; supports per-command authorization
- TACACS+ over TLS 1.3: RFC 9887 (December 2025) — encrypted transport
- RADIUS: RFC 2865 (authentication), RFC 2866 (accounting) — combines authn+authz
  in single exchange; lacks per-command authorization

### TLS Certificate Rotation
- CA/Browser Forum current maximum: 398 days
- CA/B Forum mandate: 47-day maximum by March 2029 (intermediate: 200 days by
  March 2026, 100 days by March 2027)
- Best practice for internal datacenter: 90 days or shorter
- NIST SP 800-57 governs cryptoperiods; NIST SP 1800-16 covers TLS management

### ACL / TCAM Scale
- Current-generation switches: 4K-18K ACL entries in standard TCAM profiles
- High-capacity TCAM modes: 128K-262K entries on some platforms
- IPv4 ACE = 1 TCAM entry; IPv6 ACE = 2 TCAM entries
- TCAM carving typically in 256-entry increments

### SIEM Logging at Scale (20K Nodes)
- Steady-state: ~1-5 EPS per device = ~100K EPS baseline
- Peak (during incidents): ~500K+ EPS
- Storage: 100K EPS ≈ 860 GB/day; 500K EPS ≈ 4.3 TB/day
- Plan for 20-30% annual growth

### DPU/SmartNIC Security Offload
- Current-generation DPUs: 400 Gbps Ethernet with hardware-accelerated IPsec,
  inline crypto, and microsegmentation enforcement
- Near line-rate inline encryption and firewalling demonstrated at 400G

### Firmware Integrity
- NIST SP 800-193 (May 2018): three pillars — protection, detection, recovery,
  anchored in hardware Roots of Trust
- OCP S.A.F.E. (October 2023): standardized third-party firmware security
  assessment covering secure boot, hard-coded credentials, memory safety,
  and debug interface removal

### PSP Security Protocol
- Google open-sourced 2022; UDP-encapsulated, per-connection keying
- Designed for SmartNIC/DPU hardware offload
- Linux kernel support merged in Linux 6.18 (2025)
- Advantage over IPsec: stateless on the NIC (key index in packet header),
  enabling millions of concurrent encrypted connections without per-SA state

## Requirement Angles Students Can Write

- east-west microsegmentation policy enforcement points (NIC, ToR, or spine)
- MACsec or equivalent link-layer encryption on backend fabric links
- management plane access controls (AAA, key-based auth, management VRF)
- multi-tenant network isolation mechanism (VRF, VXLAN VNI segmentation)
- automated security policy distribution across thousands of switches
- centralized security event logging with SIEM integration
- firmware integrity verification (OCP S.A.F.E. or equivalent)
- TLS certificate lifecycle management with automated rotation
- ACL/TCAM capacity for tenant or job-level policy enforcement
- frontend data-in-transit encryption (IPsec/PSP with DPU offload)

## Common Mistakes

- treating VXLAN segmentation as cryptographic isolation — it provides logical
  separation only; encryption requires MACsec or IPsec
- specifying security controls without considering performance impact on RDMA
  traffic
- ignoring DPU/SmartNIC offload when specifying inline security functions
- applying perimeter-only security to an east-west-dominated AI fabric
- using RADIUS for network device management when per-command authorization is
  needed (RADIUS lacks this; TACACS+ provides it)

## Categories Most Affected

- `10-network-security`
- `11-out-of-band-management`
- `19-external-connectivity`
- `09-rdma-transport` — security controls must not break lossless RDMA

## Standards and References

- IEEE 802.1AE-2018 (MACsec)
- IEEE 802.1AEcg-2017 (MACsec GCM-AES-256)
- IEEE 802.1X-2020 (port-based network access control)
- NIST SP 800-207 (Zero Trust Architecture)
- NIST SP 800-207A (Zero Trust for Cloud-Native Multi-Cloud)
- NIST SP 800-53 Rev. 5 (security and privacy controls)
- NIST SP 800-193 (Platform Firmware Resiliency)
- NIST SP 800-57 (Key Management / cryptoperiods)
- RFC 4301–4309 (IPsec architecture)
- RFC 8446 (TLS 1.3)
- RFC 8555 (ACME — automated certificate management)
- RFC 8907 (TACACS+)
- RFC 9887 (TACACS+ over TLS 1.3)
- RFC 5424 (Syslog Protocol)
- OCP S.A.F.E. (firmware security audits)
- PSP Security Protocol (Google, open-sourced 2022)
