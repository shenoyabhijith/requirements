# Inferencing Team Requirements

**Focus:** Network infrastructure requirements for real-time AI inference serving
at 20,000 GPU scale.

## Key Considerations for Inferencing Networks

- **Low latency** is especially important — inference serving has strict SLA requirements
- **High throughput** for concurrent model serving across thousands of GPUs
- **Predictable performance** — tail latency matters for user-facing applications
- **Efficient load balancing** to distribute inference requests across GPU pools
- **Model parallelism** networking for large models that span multiple GPUs
- **Batch inference** may tolerate slightly higher latency but needs sustained bandwidth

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
- Cross-check with the training team on shared physical and validation topics
- Use inferencing-specific metrics such as latency, tail latency, throughput, and time to first token when they are relevant

## File Naming

All files must follow: `REQ-INF-{CAT}-{NNN}.md`

Example: `REQ-INF-SF-001.md` (Inferencing, Switching Fabric, requirement #001)
