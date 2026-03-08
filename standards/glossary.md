# Glossary of AI Datacenter Networking Terms

Use these terms consistently across all requirements. When a term appears in this
glossary, use the exact phrasing shown here.

---

## Network Architecture

| Term | Definition |
|------|-----------|
| **Spine-leaf topology** | Two-tier Clos network where every leaf connects to every spine, providing predictable latency and high bisection bandwidth |
| **Fat-tree topology** | Multi-tier folded Clos network providing full bisection bandwidth at scale |
| **Rail-optimized topology** | Network design where each GPU NIC connects to a dedicated "rail" network plane, reducing the number of spine switches needed |
| **Pod** | A self-contained unit of compute and network infrastructure, typically 1-4 racks sharing a set of leaf switches |
| **SuperPod** | A larger aggregation of pods, typically 32-64 nodes, connected via a shared spine tier |
| **Fabric** | The complete set of switches and links forming the network interconnect |
| **Bisection bandwidth** | The minimum bandwidth available when the network is divided into two equal halves |
| **Oversubscription ratio** | The ratio of total ingress bandwidth to total egress bandwidth at a given network tier |
| **Non-blocking fabric** | A switching fabric where any input port can communicate with any output port at full line rate simultaneously (1:1 oversubscription) |

## GPU Networking

| Term | Definition |
|------|-----------|
| **GPU compute node** | A server containing one or more NVIDIA GPUs, along with CPUs, memory, and NICs |
| **GPU interconnect fabric** | The network specifically connecting GPUs for collective communication operations |
| **Frontend network** | The network connecting GPU compute nodes to storage systems, management infrastructure, and external services |
| **Backend network** | The GPU-to-GPU communication network used for training or distributed inference |
| **NIC (Network Interface Card)** | The hardware adapter connecting a compute node to the network |
| **SmartNIC / DPU** | A programmable network adapter that offloads networking, security, and storage functions from the host CPU |
| **GPU-Direct RDMA** | Technology allowing GPUs to directly read/write remote GPU memory over the network without CPU involvement |

## Transport and Protocols

| Term | Definition |
|------|-----------|
| **RDMA (Remote Direct Memory Access)** | Network protocol enabling direct memory-to-memory data transfer without CPU involvement |
| **RoCEv2 (RDMA over Converged Ethernet v2)** | RDMA protocol encapsulated in UDP/IP, enabling RDMA over standard Ethernet |
| **InfiniBand** | High-performance interconnect technology providing low-latency, high-bandwidth communication with built-in lossless transport |
| **Lossless Ethernet** | Ethernet configuration using PFC and ECN to prevent packet drops |
| **PFC (Priority-based Flow Control)** | IEEE 802.1Qbb mechanism that pauses specific traffic priorities to prevent buffer overflow |
| **ECN (Explicit Congestion Notification)** | IETF RFC 3168 mechanism where switches mark packets instead of dropping them to signal congestion |
| **DCQCN** | Data Center Quantized Congestion Notification — congestion control algorithm combining ECN and rate limiting |

## Collective Operations

| Term | Definition |
|------|-----------|
| **Collective operation** | Multi-GPU communication pattern used in distributed training |
| **All-reduce** | Collective operation that reduces data across all GPUs and distributes the result to all GPUs |
| **All-gather** | Collective operation that gathers data from all GPUs and distributes the complete dataset to all GPUs |
| **Reduce-scatter** | Collective operation that reduces data and scatters different portions to different GPUs |
| **All-to-all** | Collective operation where every GPU sends distinct data to every other GPU |
| **Broadcast** | Collective operation where one GPU sends data to all other GPUs |

## Performance Metrics

| Term | Definition |
|------|-----------|
| **Job completion time (JCT)** | Total wall-clock time to complete a training or inference job |
| **Tail latency** | The latency experienced by the slowest requests (typically p99 or p99.9) |
| **Throughput** | The rate of successful data delivery, measured in Gbps, Tbps, or tokens/second |
| **GPU utilization** | Percentage of time GPUs are actively computing vs. waiting for network I/O |
| **Model FLOPS utilization (MFU)** | Ratio of achieved floating-point operations to theoretical peak |
| **Tokens per second** | Inference throughput metric measuring how many tokens the system generates per second |
| **Time to first token (TTFT)** | Latency from receiving an inference request to generating the first output token |

## Switching and Routing

| Term | Definition |
|------|-----------|
| **Top-of-rack (ToR) switch** | Access-layer switch mounted at the top of a server rack, connecting servers to the fabric |
| **Leaf switch** | Access-layer switch connecting endpoints (servers, storage) to the spine tier |
| **Spine switch** | Aggregation-layer switch providing connectivity between leaf switches |
| **Super-spine switch** | Third-tier switch providing connectivity between spine tiers in large-scale fabrics |
| **ECMP (Equal-Cost Multi-Path)** | Routing technique distributing traffic across multiple equal-cost paths |
| **Adaptive routing** | Dynamic path selection based on real-time congestion information |
| **BGP (Border Gateway Protocol)** | Routing protocol commonly used as the underlay in datacenter fabrics |
| **EVPN-VXLAN** | Overlay technology combining Ethernet VPN control plane with VXLAN data plane |

## Management and Operations

| Term | Definition |
|------|-----------|
| **Streaming telemetry** | Real-time push-based network monitoring using protocols like gNMI or gRPC |
| **Intent-based networking** | Network management approach where operators declare desired outcomes and the system configures itself |
| **Infrastructure as Code (IaC)** | Managing network configuration through version-controlled code |
| **Out-of-band management** | Dedicated management network physically separate from production traffic |
| **IPAM (IP Address Management)** | System for planning, tracking, and managing IP address space |

## Standards References

| Standard | Description |
|----------|-------------|
| IEEE 802.3bs | 200 Gbps and 400 Gbps Ethernet |
| IEEE 802.3df | 800 Gbps and 1.6 Tbps Ethernet |
| IEEE 802.1Qbb | Priority-based Flow Control (PFC) |
| IEEE 802.1Qaz | Enhanced Transmission Selection (ETS) |
| IETF RFC 2119 | Requirement keywords (SHALL, SHOULD, MAY) |
| IETF RFC 3168 | Explicit Congestion Notification (ECN) |
| IETF RFC 7938 | Use of BGP in Large-Scale Data Centers |
| IETF RFC 8365 | EVPN Overlay Framework |
| OCP | Open Compute Project specifications |
