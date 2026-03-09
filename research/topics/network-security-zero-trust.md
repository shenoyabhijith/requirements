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

## Requirement Angles Students Can Write

- east-west microsegmentation policy enforcement points (NIC, ToR, or spine)
- MACsec or equivalent link-layer encryption on backend fabric links
- management plane access controls (AAA, key-based auth, management VRF)
- multi-tenant network isolation mechanism (VRF, VXLAN VNI segmentation)
- automated security policy distribution across thousands of switches
- centralized security event logging with SIEM integration
- firmware integrity verification (OCP S.A.F.E. or equivalent)

## Common Mistakes

- treating VXLAN segmentation as cryptographic isolation — it provides logical
  separation only; encryption requires MACsec or IPsec
- specifying security controls without considering performance impact on RDMA
  traffic
- ignoring DPU/SmartNIC offload when specifying inline security functions
- applying perimeter-only security to an east-west-dominated AI fabric

## Categories Most Affected

- `10-network-security`
- `11-out-of-band-management`
- `19-external-connectivity`

## Standards and References

- IEEE 802.1AE-2018 (MACsec)
- IEEE 802.1X-2020 (port-based network access control)
- NIST SP 800-207 (Zero Trust Architecture)
- NIST SP 800-53 Rev. 5 (security and privacy controls)
- RFC 4301–4309 (IPsec architecture)
- RFC 8446 (TLS 1.3)
- OCP S.A.F.E. (firmware security audits)
