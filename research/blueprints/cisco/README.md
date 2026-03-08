# Cisco AI Datacenter Network Reference Architectures

## Overview

Cisco's AI datacenter networking strategy centers on custom Silicon One switching ASICs,
the Nexus platform family, and the Nexus Hyperfabric management platform. Cisco has
invested heavily in validated designs that align with NVIDIA's Enterprise Reference
Architectures, positioning Nexus switches as the Ethernet fabric for GPU clusters.

## Key Products and Platforms

### Silicon One G300 (February 2026)

Cisco's latest switching silicon for AI datacenters:

- **102.4 Tbps switching capacity** in a single chip
- **Designed for gigawatt-scale AI clusters** supporting training, inference, and agentic workloads
- **28% improvement in job completion time** through optimized GPU utilization
- **100% liquid-cooled designs** available
- **~70% improvement in energy efficiency** with new optics

### Nexus 9000 Series

Primary platform for AI datacenter fabrics:

- Spine and leaf switches for large-scale GPU clusters
- RoCEv2/RDMA support with lossless Ethernet
- Deep buffer options for handling AI traffic bursts
- Integration with NVIDIA HGX systems

### Nexus One Management Platform

Unified management plane for AI datacenter operations:

- Rapid fabric standup and configuration
- Predictable scaling
- Secure and efficient operations
- Single pane of glass across Nexus platforms

### Cisco 8000 Series

High-end routing platforms powered by Silicon One:

- Data center interconnect (DCI) between AI clusters
- WAN and backbone connectivity
- 400G and 800G port options

## Reference Architectures

### Nexus Hyperfabric AI Enterprise Reference Architecture

Cisco's validated, scalable blueprint for AI/ML workloads:

- Compliant with **NVIDIA Enterprise Reference Architecture** for HGX H200 and Spectrum-X
- Based on Cisco Silicon One switches
- Validated configurations for GPU cluster networking
- End-to-end tested with NVIDIA GPU systems

### Cisco Data Center Networking Blueprint for AI/ML

Detailed design guidance covering:

- Lossless Ethernet fabric configuration for RoCEv2
- PFC and ECN setup for AI workload traffic
- QoS policies optimized for GPU collective operations
- Spine-leaf topology designs at various scales

## Network Design Approach

### Lossless Ethernet for AI

Cisco's approach to lossless Ethernet fabric:

- **PFC (Priority-based Flow Control):** Per-priority pause for RoCEv2 traffic
- **ECN (Explicit Congestion Notification):** Proactive congestion signaling
- **DCQCN:** Combined PFC + ECN congestion control
- **Deep packet buffers:** Absorb microbursts from GPU collectives
- **Dedicated lossless queues:** Separate RoCEv2 from other traffic

### Topology Recommendations

- **Two-tier spine-leaf** for single-pod deployments
- **Three-tier (super-spine)** for multi-pod, large-scale clusters
- **Non-blocking fabric** with 1:1 oversubscription at leaf-to-spine
- **ECMP load balancing** across spine paths

## Scale Considerations

- Silicon One G300 enables very large AI clusters with fewer switch tiers
- 102.4 Tbps per chip reduces the number of spine switches needed
- Nexus Hyperfabric simplifies operations at scale
- Liquid cooling support addresses power density challenges

## Key Specifications

| Component | Specification |
|-----------|--------------|
| Silicon One G300 switching capacity | 102.4 Tbps |
| JCT improvement (vs. previous gen) | 28% |
| Energy efficiency improvement | ~70% (with new optics) |
| Cooling options | Air-cooled and 100% liquid-cooled |
| Port speeds | 400G, 800G |
| NVIDIA RA compliance | HGX H200, Spectrum-X |

## Sources

- [Cisco AI Networking in Data Centers](https://www.cisco.com/site/us/en/solutions/artificial-intelligence/ai-networking-in-data-center/index.html)
- [Silicon One G300 Announcement (Feb 2026)](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2026/m02/cisco-announces-new-silicon-one-g300.html)
- [Cisco Nexus Delivers New AI Innovations with NVIDIA](https://blogs.cisco.com/datacenter/cisco-nexus-delivers-new-ai-innovations-with-nvidia)
- [Nexus Hyperfabric AI Enterprise Reference Architecture](https://www.cisco.com/c/en/us/products/collateral/data-center-networking/nexus-hyperfabric/hyperfabric-ai-era-ds.html)
- [Cisco Nexus One — Networking for the Agentic Era](https://blogs.cisco.com/datacenter/networking-for-the-agentic-era-cisco-unveils-new-innovations-in-scale-and-simplicity)
- [Nexus 9000 Series for AI Clusters White Paper](https://www.cisco.com/c/en/us/products/collateral/switches/nexus-9000-series-switches/nexus-9000-series-switches-ai-clusters-wp.html)
- [Cisco Data Center Networking Blueprint for AI/ML Applications](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-data-center-networking-blueprint-for-ai-ml-applications.html)
