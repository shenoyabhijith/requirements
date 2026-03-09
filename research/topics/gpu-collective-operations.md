# Topic Brief: GPU Interconnect and Collective Operations

## Why It Matters

Distributed AI training requires thousands of GPUs to synchronize gradients after
every iteration. The interconnect hierarchy (intra-node NVLink, inter-node network)
determines collective operation throughput. A single stalled GPU stalls the entire
job, making the backend network the critical path for cluster-wide efficiency.

## Core Design Elements

- NVLink provides 900 GB/s–1.8 TB/s per GPU within a node or domain, 10–36x
  higher than per-GPU network bandwidth
- Inter-node backend NICs operate at 400–800 Gb/s per GPU (one NIC per GPU is
  the standard for backend connectivity)
- All-reduce is the dominant collective: ring all-reduce is bandwidth-optimal but
  latency scales with GPU count; hierarchical (tree) all-reduce reduces
  cross-network traffic by aggregating within NVLink domains first
- NCCL selects the optimal algorithm automatically and uses PXN to combine NVLink
  and PCIe paths for network traffic optimization
- Backend and frontend networks must be physically or logically separated to
  prevent scheduling, storage, and API traffic from interfering with collectives

## Requirement Angles Students Can Write

- minimum per-GPU backend NIC bandwidth (400 Gb/s baseline, 800 Gb/s target)
- physical or logical separation of backend, frontend, storage, and management
  networks
- lossless transport (PFC + ECN + DCQCN) on the backend fabric — a dropped packet
  can stall an all-reduce across thousands of GPUs
- support for jumbo frames (9000-byte MTU) on backend interfaces
- per-GPU aggregate bandwidth for the full interconnect hierarchy

## Common Mistakes

- writing interconnect requirements without distinguishing intra-node (NVLink)
  from inter-node (network) scope
- specifying bandwidth per server instead of per GPU
- ignoring the hierarchical nature of collective algorithms when setting latency
  targets
- combining backend and frontend requirements into a single network specification

## Categories Most Affected

- `02-gpu-interconnect`
- `04-switching-fabric`
- `09-rdma-transport`
- `01-network-topology`

## Standards and References

- IEEE 802.1Qbb (PFC for lossless Ethernet)
- IEEE 802.3df-2024 (800GbE)
- OCP ESUN v1.0 (AI Fabric Header, Link Level Retry, Credit Based Flow Control)
- Ultra Ethernet Consortium (UEC) 1.0 (AI/HPC Ethernet transport)
- DCQCN (rate-based congestion control for RoCEv2)
- Vendor blueprints in `research/blueprints/` for NVLink domain sizing
