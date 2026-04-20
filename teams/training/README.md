# Training Team Requirements

**Focus:** Network infrastructure requirements for large-scale distributed
generative LLM training at 20,000 GPU scale.

## Key Considerations for Training Networks

- **Lossless transport** is especially important — collective operations cannot tolerate packet loss
- **Maximum bisection bandwidth** — all-reduce operations require full fabric throughput
- **RDMA support** (RoCEv2) for GPU-direct communication
- **Congestion management** — PFC, ECN, and advanced buffer management are essential
- **Scale-out topology** — fat-tree or rail-optimized designs for 20K GPUs
- **Job completion time (JCT)** is the primary performance metric
- **Checkpoint/restart networking** — fast access to distributed storage for model checkpoints
- **Multi-tenancy** — supporting multiple concurrent training jobs

## Student Assignments

| Student | Focus Area | Categories |
|---------|-----------|------------|
| Student 1 | Fabric & Topology | 01-network-topology, 02-gpu-interconnect, 03-spine-leaf-architecture, 04-switching-fabric, 13-cabling-optics |
| Student 2 | Transport & Performance | 05-routing-protocols, 06-load-balancing, 09-rdma-transport, 15-high-availability, 17-ip-addressing, 20-performance-testing |
| Durcklyne Dauphin | QoS & Congestion | 07-quality-of-service, 08-congestion-management |
| Dave Perez | Automation & Storage | 16-network-automation, 18-storage-networking |
| Student 3 | Traffic & Reliability | 14-power-cooling |
| Student 4 | Operations & Security | 10-network-security, 11-out-of-band-management, 12-monitoring-telemetry, 19-external-connectivity |

See [guides/CATEGORY-ASSIGNMENTS.md](../../guides/CATEGORY-ASSIGNMENTS.md) for
grouping rationale and cross-team coordination pairs.

## Working Rules

- Work only in your assigned category directories
- Read the local category README, such as [01-network-topology/README.md](./01-network-topology/README.md), before drafting requirements there
- Cross-check with the inferencing team on shared physical and validation topics
- Use training-specific metrics such as job completion time, GPU utilization, all-reduce behavior, and checkpoint performance when they are relevant

## File Naming

All files must follow: `REQ-TRN-{CAT}-{NNN}.md`

Example: `REQ-TRN-RDMA-001.md` (Training, RDMA Transport, requirement #001)
