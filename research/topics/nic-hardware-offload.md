# Topic Brief: NIC Hardware Offload for AI Fabrics

## Why It Matters

At 400-800 Gbps per NIC, software-based RDMA transport processing and congestion
control cannot keep pace with line-rate traffic without consuming host CPU cycles
needed for inference preprocessing, training data pipeline, and job scheduling.
Hardware offload of RoCEv2 transport, DCQCN congestion control, and adaptive routing
is essential for GPU compute nodes where every CPU cycle spent on networking is a
cycle not spent on feeding the GPU pipeline.

## Core Design Elements

### RoCEv2 Transport Offload

RoCEv2 (RDMA over Converged Ethernet v2) encapsulates RDMA transport in UDP/IP
headers (UDP destination port 4791), enabling Layer 3 routing across the datacenter
fabric. Full hardware offload means the NIC handles:

- Connection setup and teardown
- Reliable transport (sequence numbers, ACK/NACK)
- Segmentation and reassembly for large messages
- Completion queue management
- Zero-copy data transfer between GPU memory and the network (GPU-Direct RDMA)

With hardware offload, steady-state RDMA data transfers consume zero host CPU cycles.

### GPU-Direct RDMA

GPU-Direct RDMA enables direct data transfer between GPU memory and the NIC without
CPU involvement or host memory copies. This is critical for both training and
inferencing:

- Eliminates two memory copies per transfer (GPU → host memory → NIC becomes
  GPU → NIC directly)
- Requires NIC and GPU to share a PCIe root complex or have peer-to-peer access
  enabled
- Production deployments report 3x speedup for model fine-tuning vs. CPU-mediated
  baselines (Red Hat benchmarks)

### DCQCN Hardware Offload

DCQCN (Data Center Quantized Congestion Notification) is the standard congestion
control algorithm for RoCEv2. Hardware offload ensures:

- Sub-microsecond reaction to ECN congestion marks
- Rate adjustment in NIC hardware without interrupting the host
- Proportional rate reduction based on ECN marking frequency
- Gradual rate recovery to avoid oscillation

Software DCQCN cannot react fast enough at 400G+ speeds — by the time a software
interrupt is processed, hundreds of packets have already been sent at the old rate.

### Adaptive Routing Offload

Hardware adaptive routing allows the NIC to select paths based on real-time congestion
information:

- Per-flowlet or per-packet path selection based on queue depth signals
- Avoids hash polarization that afflicts static 5-tuple ECMP
- Particularly important for training all-reduce traffic with low header entropy
- Some implementations use switch-provided congestion telemetry; others use
  NIC-local observations

### NIC Platform Generations

| NIC Generation | Speed | Key Offloads | PCIe | Platform |
|---------------|-------|-------------|------|----------|
| ConnectX-7 | 400 Gbps | RoCEv2, DCQCN, GPU-Direct RDMA | Gen5 | DGX H100, DGX B200 |
| ConnectX-8 SuperNIC | 800 Gbps | RoCEv2, DCQCN, adaptive routing, GPU-Direct RDMA | Gen6 | HGX B200 (OEM), GB200 NVL72 (mid-2025+) |
| ConnectX-9 SuperNIC | 1.6 Tbps | Full offload + UEC transport | Gen6+ | Vera Rubin platform (future) |

Note: NVIDIA brands ConnectX-8 and later as **SuperNIC** (not SmartNIC). The
SuperNIC designation indicates additional AI-specific offloads beyond standard
SmartNIC capabilities, including adaptive routing and enhanced congestion control
for collective operations.

### Ultra Ethernet Consortium (UEC) Transport

UEC Specification 1.0, released June 2025, defines a new Ethernet transport
purpose-built for AI/HPC workloads. Key features:

- **Ultra Ethernet Transport (UET)**: new transport protocol with intelligent flow
  control, replacing RoCEv2 + DCQCN for AI workloads
- **Congestion Signaling (CSIG)**: high-fidelity congestion information carried in
  data packets, replacing ECN's single-bit signal
- **Programmable Congestion Management (PCM)**: planned for 2026, enables
  operator-tunable congestion behavior
- **Multi-vendor interoperability**: standardized across NICs, switches, and optics

UEC-compliant hardware is expected in production late 2025 / early 2026. UEC may
supersede RoCEv2 + DCQCN as the standard AI Ethernet transport within 1-2 years.
Requirements should accommodate both RoCEv2 and UEC transport.

## Training vs. Inferencing Considerations

| Aspect | Training | Inferencing |
|--------|----------|------------|
| GPU-Direct RDMA | Mandatory (all-reduce) | Critical (model-parallel) |
| DCQCN tuning | Aggressive recovery for throughput | Conservative for latency |
| Adaptive routing | Essential (elephant flows, low entropy) | Beneficial but less critical |
| UEC readiness | High priority (future-proofing) | Important but less urgent |
| NIC bandwidth | 800G target (ConnectX-8) | 400G often sufficient |

## Requirement Angles Students Can Write

- Hardware-offloaded RoCEv2 transport with zero CPU involvement for data transfers
- GPU-Direct RDMA support on all backend NICs
- Hardware DCQCN with sub-microsecond congestion response
- Hardware adaptive routing for congestion-aware path selection
- UEC transport readiness (firmware-upgradable)
- NIC-to-GPU PCIe topology requirements for GPU-Direct RDMA

## Common Mistakes

- Specifying "RDMA support" without requiring hardware offload — software RDMA
  emulation exists but cannot sustain line rate at 400G+
- Requiring specific NIC vendor/model in the requirement statement (use
  "backend NIC" or "network interface card" with capability requirements)
- Ignoring PCIe topology constraints for GPU-Direct RDMA (NIC and GPU must be
  on the same root complex)
- Treating DCQCN and adaptive routing as switch-only features — both require
  NIC hardware support

## Categories Most Affected

- `02-gpu-interconnect`
- `09-rdma-transport`
- `04-switching-fabric`
- `08-congestion-management`

## Standards and References

- IBTA RoCEv2 Specification (RDMA over Converged Ethernet v2)
- IETF RFC 3168 (ECN)
- IEEE 802.1Qbb (PFC)
- OCP ESUN v1.0 (Ethernet for Scale-Up Networking — AI Fabric Header, Link Level
  Retry, Credit Based Flow Control)
- Ultra Ethernet Consortium (UEC) Specification 1.0 (released June 2025)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments"
  (SIGCOMM 2015)
- PCIe 6.0 Specification (64 GT/s PAM4)
