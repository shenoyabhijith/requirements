# NVIDIA AI Datacenter Network Reference Architectures

## Overview

NVIDIA provides comprehensive reference architectures for AI datacenter networking through
its DGX SuperPOD platform, offering both InfiniBand and Ethernet networking options.
NVIDIA's approach spans GPU-level interconnect (NVLink), node-level fabric (InfiniBand or
Ethernet), and cluster-level management (Mission Control).

## Key Reference Architectures

### DGX SuperPOD

The DGX SuperPOD is NVIDIA's flagship AI infrastructure reference architecture, designed
for enterprise and research deployments at scale.

- **Scalable Units (SU):** Each SU contains 72 DGX B300 systems; SuperPOD can scale beyond 64 SUs (2,000+ nodes)
- **DGX GB200:** Latest generation powered by Grace CPUs and Blackwell GPUs
- **DGX B300:** Current-generation 8-GPU system with NVLink interconnect
- **DGX H100:** Previous generation, widely deployed in production

### Network Tiers

NVIDIA's architecture defines three distinct network layers:

1. **NVLink Domain (Intra-Node/NVL72):**
   - NVLink Switch System extends to 72-GPU domains
   - Tensor parallelism runs entirely within NVLink domain
   - No external network traffic needed for intra-domain communication

2. **GPU Interconnect Fabric (Backend Network):**
   - InfiniBand (Quantum) or Ethernet (Spectrum-X) options
   - Supports data parallelism and pipeline parallelism across nodes
   - Requires lossless, low-latency transport

3. **Frontend/Management Network:**
   - Standard Ethernet for storage access, management, and external connectivity

## InfiniBand Option: NVIDIA Quantum

- **Quantum-X800 InfiniBand:** Latest generation XDR switching
- **NDR InfiniBand:** 400 Gbps per port per direction
- **SHARP (Scalable Hierarchical Aggregation and Reduction Protocol):** In-network computing for collective operations
- **Sub-2 microsecond MPI latency**
- **Built-in lossless transport** — no need for PFC/ECN configuration
- **Adaptive routing** with congestion awareness

### InfiniBand Advantages
- Purpose-built for RDMA from the ground up
- In-network computing (SHARP) accelerates all-reduce operations
- Simpler configuration — lossless by design
- Lower latency than Ethernet alternatives

### InfiniBand Disadvantages
- 1.5-2.5x higher per-port cost (switches, NICs, specialized staff)
- Smaller vendor ecosystem
- Less operational familiarity for most network teams

## Ethernet Option: NVIDIA Spectrum-X

- **Spectrum-X 800G:** High-performance Ethernet for AI compute interconnect
- **RoCEv2 Support:** RDMA over Converged Ethernet
- **Adaptive routing** and congestion management
- **BlueField DPU integration** for network offload

### Ethernet Advantages
- Lower per-port cost
- Broader vendor ecosystem and interoperability
- Familiar operational model for network teams
- Meta validated RoCE at 24,000-GPU scale with equivalent performance to InfiniBand

### Ethernet Disadvantages
- Requires careful PFC/ECN/DCQCN tuning for lossless operation
- Higher configuration complexity
- No native in-network computing equivalent to SHARP

## Network Topology: Rail-Optimized Design

NVIDIA recommends rail-optimized topology for large GPU clusters:

- Each GPU NIC connects to a dedicated "rail" network plane
- Reduces spine switch requirements compared to traditional fat-tree
- GPU N across all nodes connects to the same rail switch
- All-reduce patterns align naturally with rail topology
- Scales efficiently to very large clusters

### Alternative: Fat-Tree Topology
- Traditional multi-tier Clos network
- Full bisection bandwidth
- More flexible traffic patterns
- Higher switch count at scale

## Scale Considerations for 150K+ GPUs

At 150,000+ GPU scale:
- SuperPOD architecture scales through multiple SUs
- Multi-tier spine networks (super-spine) typically required
- Rail-optimized topology reduces switch count significantly
- Network management and telemetry become critical
- NVIDIA Mission Control provides cluster-scale management

## Key Specifications

| Component | Specification |
|-----------|--------------|
| NVLink bandwidth (GB200) | 1.8 TB/s per GPU |
| InfiniBand NDR per port | 400 Gbps |
| InfiniBand XDR per port | 800 Gbps |
| Spectrum-X Ethernet per port | 800 Gbps |
| SuperPOD SU size | 72 DGX B300 nodes |
| Maximum SU count | 64+ (2,000+ nodes) |
| MPI latency (InfiniBand) | < 2 microseconds |

## Sources

- [DGX SuperPOD Architecture (H100)](https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-h100/latest/dgx-superpod-architecture.html)
- [DGX SuperPOD Product Page](https://www.nvidia.com/en-us/data-center/dgx-superpod/)
- [DGX SuperPOD B300 Spectrum-4 Ethernet Reference Architecture](https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/dgx-superpod-architecture.html)
- [DGX SuperPOD GB200 Reference Architecture](https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-gb200/latest/dgx-superpod-components.html)
- [SuperPOD B300 Quantum-X800 InfiniBand Reference Architecture](https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300-xdr/latest/abstract.html)
- [NVIDIA DGX SuperPOD Data Center Design Reference Guide (PDF)](https://docs.nvidia.com/nvidia-dgx-superpod-data-center-design-dgx-h100.pdf)
- [InfiniBand vs Ethernet for AI Clusters (Vitex)](https://www.vitextech.com/blogs/blog/infiniband-vs-ethernet-for-ai-clusters-effective-gpu-networks-in-2025)
- [InfiniBand vs Ethernet GPU Clusters 800G Architecture Guide (Introl)](https://introl.com/blog/infiniband-vs-ethernet-gpu-clusters-800g-architecture)
- [AI Data Center Networking: How GPU Clusters Are Changing Network Design](https://www.thenetworkdna.com/2026/03/ai-data-center-networking-how-gpu.html)
