# AI Datacenter Network Reference Blueprints

This directory contains summarized research on AI datacenter network reference
architectures from major vendors. Use this material as technical background when
writing requirements, but keep requirement statements strictly **vendor-neutral**.

## Vendor Summaries

| Vendor | Focus Areas | Directory |
|--------|-------------|-----------|
| [NVIDIA](nvidia/) | DGX SuperPOD, InfiniBand, Spectrum Ethernet, rail-optimized topology | `nvidia/` |
| [Cisco](cisco/) | Nexus platforms, Silicon One, ACI, RoCE/lossless Ethernet | `cisco/` |
| [Juniper](juniper/) | QFX/PTX platforms, Apstra fabric management, EVPN-VXLAN | `juniper/` |
| [Arista](arista/) | 7800/7060X platforms, CloudVision, AI spine architecture | `arista/` |

## How to Use This Research

1. **Understand the landscape** — read each vendor's approach to AI networking
2. **Extract common themes** — identify requirements that all vendors address
3. **Identify differentiators** — understand where vendor approaches diverge
4. **Write vendor-neutral requirements** — describe the capability, not the product
5. **Reference standards** — use IEEE/IETF/OCP standards, not vendor specs

## Source Hygiene

- Treat official vendor reference architectures as design context, not requirement text
- Prefer open standards when setting measurable requirements
- Use `research/topics/` for vendor-neutral topic briefs that cut across categories
- Be cautious with third-party articles; they are background only, not primary evidence

## Common Themes Across Vendors

- Spine-leaf / fat-tree topologies with non-blocking fabrics
- 400G/800G Ethernet or InfiniBand interconnects
- Lossless transport (PFC + ECN) for RDMA/RoCEv2
- Rail-optimized network designs for GPU clusters
- Adaptive routing and advanced load balancing
- Streaming telemetry and AI-driven network analytics
- Network automation and intent-based provisioning
