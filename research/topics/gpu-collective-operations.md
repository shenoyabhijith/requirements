# Topic Brief: GPU Interconnect and Collective Operations

## Why It Matters

Distributed AI training requires thousands of GPUs to synchronize gradients after
every iteration. The interconnect hierarchy (intra-node NVLink, inter-node network)
determines collective operation throughput. A single stalled GPU stalls the entire
job, making the backend network the critical path for cluster-wide efficiency.

## Core Design Elements

### Interconnect Hierarchy

- NVLink provides 900 GB/s (NVLink 4.0, H100) to 1.8 TB/s (NVLink 5.0, B200)
  per GPU bidirectional within a node or NVLink domain — 10-36x higher than
  per-GPU network bandwidth
- Inter-node backend NICs operate at 400 Gbps (ConnectX-7) to 800 Gbps
  (ConnectX-8 SuperNIC with PCIe Gen6) per GPU; one NIC per GPU is the standard
  for backend connectivity
- Next-generation targets: ConnectX-9 SuperNIC at 1.6 Tbps per GPU (Vera Rubin
  platform timeframe)

### GPU Compute Node NIC Configuration

- NVIDIA DGX H100: 8 GPUs, **10 NICs total** (8 x ConnectX-7 400G for backend,
  2 x ConnectX-7 400G for frontend/storage). Aggregate backend bandwidth: 3.2 Tbps
- NVIDIA DGX B200: 8 x B200 GPUs, 8 x ConnectX-7 400G backend NICs (some OEM
  HGX B200 configurations integrate ConnectX-8 SuperNICs at 800G)
- NVIDIA GB200 NVL72: 72 GPUs, 72 NICs (1:1 ratio), 130 TB/s NVLink system
  bandwidth. Initial deployments use ConnectX-7 at 400G; mid-2025+ deployments
  use ConnectX-8 at 800G

### Collective Operations

- All-reduce is the dominant collective: ring all-reduce is bandwidth-optimal but
  latency scales linearly with GPU count; tree all-reduce reduces latency to
  logarithmic scaling — doubling GPUs adds only one additional hop
- NCCL selects the optimal algorithm automatically and uses PXN to combine NVLink
  and PCIe paths for network traffic optimization
- NCCL 2.27 introduced single-kernel implementation and SHARP support for
  AllGather and ReduceScatter over NVLink and InfiniBand
- At 20,000 GPU scale, hierarchical (tree) algorithms are essential; flat ring
  all-reduce latency would be prohibitive

### Network Separation

- Backend and frontend networks must be physically or logically separated to
  prevent scheduling, storage, and API traffic from interfering with collectives
- Training requires physical separation; inferencing can use logical separation
  with strict traffic isolation
- Typical AI cluster has 4 distinct networks: backend (400-800G, lossless),
  frontend (25-100G, lossy), storage (100-400G, burst), out-of-band management
  (1-10G)

## Requirement Angles Students Can Write

- Minimum per-GPU backend NIC bandwidth (400 Gbps baseline, 800 Gbps target)
- Physical or logical separation of backend, frontend, storage, and management
  networks
- Lossless transport (PFC + ECN + DCQCN) on the backend fabric — a dropped packet
  can stall an all-reduce across thousands of GPUs
- Support for jumbo frames (9000-byte NIC MTU, 9216-byte switch MTU) on backend
  interfaces
- Per-GPU aggregate bandwidth for the full interconnect hierarchy
- 1:1 NIC-to-GPU ratio for backend connectivity
- GPU-Direct RDMA support on all backend NICs
- Rail-optimized topology alignment
- Hierarchical collective operation support (NVLink-local aggregation)
- NIC hardware offload for RoCEv2, DCQCN, and adaptive routing

## Training vs. Inferencing Considerations

| Aspect | Training | Inferencing |
|--------|----------|------------|
| Bandwidth demand | 800G per GPU target (all-reduce bound) | 400G per GPU often sufficient |
| Network separation | Physical separation required | Logical separation acceptable |
| Collective pattern | Synchronized barriers (all-reduce) | Request-driven, variable |
| NIC-to-GPU ratio | 1:1 mandatory | 1:1 required |
| Hierarchical collectives | Essential at scale | Less critical |
| Fault blast radius | Entire job restarts | Requests re-routed |

## Common Mistakes

- Writing interconnect requirements without distinguishing intra-node (NVLink)
  from inter-node (network) scope
- Specifying bandwidth per server instead of per GPU
- Ignoring the hierarchical nature of collective algorithms when setting latency
  targets
- Combining backend and frontend requirements into a single network specification
- Citing vendor-specific NIC models in the requirement statement (use
  "backend NIC" or "network interface card" instead)

## Categories Most Affected

- `02-gpu-interconnect`
- `04-switching-fabric`
- `09-rdma-transport`
- `01-network-topology`

## Standards and References

- IEEE 802.3bs (400GbE)
- IEEE 802.3df-2024 (800GbE)
- IEEE 802.1Qbb (PFC for lossless Ethernet)
- IETF RFC 3168 (ECN)
- IBTA RoCEv2 Specification
- OCP ESUN v1.0 (AI Fabric Header, Link Level Retry, Credit Based Flow Control)
- Ultra Ethernet Consortium (UEC) 1.0 (AI/HPC Ethernet transport)
- DCQCN (rate-based congestion control for RoCEv2)
- Vendor blueprints in `research/blueprints/` for NVLink domain sizing
