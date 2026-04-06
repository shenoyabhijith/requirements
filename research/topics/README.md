# Topic Briefs

These briefs synthesize recurring technical themes that show up across multiple
vendor blueprints and requirement categories.

Use them when you need to translate research into vendor-neutral requirements.

## Current Briefs

### Foundational Topics

- [lossless-ethernet.md](./lossless-ethernet.md) — PFC, ECN, DCQCN, and lossless transport design
- [adaptive-routing.md](./adaptive-routing.md) — ECMP, congestion-aware path selection, and flow balancing
- [rail-optimized-topologies.md](./rail-optimized-topologies.md) — rail-based network planes for GPU clusters
- [gpu-collective-operations.md](./gpu-collective-operations.md) — NVLink, all-reduce patterns, backend/frontend separation
- [spine-leaf-fabric-design.md](./spine-leaf-fabric-design.md) — Clos topology, oversubscription, tier design at scale
- [switching-fabric-performance.md](./switching-fabric-performance.md) — bisection bandwidth, buffer depth, cut-through latency
- [nic-hardware-offload.md](./nic-hardware-offload.md) — RoCEv2, DCQCN, GPU-Direct RDMA, adaptive routing offload, UEC readiness

### Infrastructure Topics

- [bgp-fabric-routing.md](./bgp-fabric-routing.md) — eBGP underlay, EVPN-VXLAN overlay, BFD, PIC convergence
- [qos-traffic-classification.md](./qos-traffic-classification.md) — DSCP mapping, traffic classes, PFC scope, scheduling
- [800g-optics-cabling.md](./800g-optics-cabling.md) — transceiver types, reach classes, structured cabling
- [power-cooling-network-switches.md](./power-cooling-network-switches.md) — switch power budgets, liquid cooling, PUE
- [ip-addressing-scale.md](./ip-addressing-scale.md) — address hierarchy, BGP unnumbered, IPAM automation
- [storage-networking-checkpoints.md](./storage-networking-checkpoints.md) — checkpoint bandwidth, parallel filesystems, NVMe-oF

### Operations and Security Topics

- [high-availability-convergence.md](./high-availability-convergence.md) — failure domains, N+1 redundancy, hitless upgrades
- [streaming-telemetry.md](./streaming-telemetry.md) — gNMI, OpenConfig YANG, microburst detection
- [network-automation-intent.md](./network-automation-intent.md) — IaC, GitOps, ZTP, drift detection, YANG models
- [oob-management.md](./oob-management.md) — BMC/Redfish, console servers, physical separation
- [network-security-zero-trust.md](./network-security-zero-trust.md) — microsegmentation, MACsec, zero trust, AAA
- [external-connectivity-dci.md](./external-connectivity-dci.md) — DCI coherent optics, WAN, inference edge, anycast
- [performance-testing-acceptance.md](./performance-testing-acceptance.md) — RFC 2544, NCCL benchmarks, JCT, acceptance matrix
- [multi-tenant-gpu-networking.md](./multi-tenant-gpu-networking.md) — VXLAN/EVPN isolation, MIG, per-tenant QoS

## How to Use These Briefs

Each brief follows the same structure:

1. **Why It Matters** — motivation for the topic in an AI datacenter context
2. **Core Design Elements** — key technical concepts and quantitative thresholds
3. **Requirement Angles** — specific requirements students can write
4. **Common Mistakes** — pitfalls to avoid
5. **Categories Most Affected** — which requirement categories to coordinate with
6. **Standards and References** — IEEE, IETF, OCP, and other standards to cite

Start with the brief that matches your category, then check the "Categories Most
Affected" section to see which other briefs you should cross-reference.
