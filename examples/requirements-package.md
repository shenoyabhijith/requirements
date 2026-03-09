# AI Datacenter Network Infrastructure Requirements Package

**Generated:** 2026-03-08 23:50:44
**Total Requirements:** 2
**Scope:** Network infrastructure supporting 150,000+ NVIDIA GPUs
**Prepared by:** SMU Network Engineering Special Topics — Spring 2026

---

## Table of Contents

### Inferencing Team

#### Switching Fabric

- [REQ-INF-SF-001](#req-inf-sf-001)
### Training Team

#### RDMA Transport

- [REQ-TRN-RDMA-001](#req-trn-rdma-001)

---

# Inferencing Team Requirements

## Switching Fabric

# Requirement: REQ-INF-SF-001

## Title

Minimum Switching Fabric Bisection Bandwidth for Inferencing Workloads

## Requirement Statement

The switching fabric **SHALL** provide a minimum non-blocking bisection bandwidth of 400 Tbps across the GPU interconnect fabric to ensure that inferencing workloads can sustain full-rate concurrent model serving across all active GPU compute nodes.

## Rationale

Large-scale inferencing deployments serving multiple large language models simultaneously require high aggregate bandwidth to prevent network bottlenecks during batched inference operations. At 150,000+ GPU scale, the switching fabric must sustain full bisection bandwidth to avoid degradation of token-generation throughput during peak demand periods where thousands of inference requests are processed concurrently.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum bisection bandwidth | 400 Tbps |
| Oversubscription ratio (leaf-to-spine) | 1:1 (non-blocking) |
| Per-port minimum line rate | 400 Gbps |
| Fabric latency (port-to-port, single hop) | Shall not exceed 2 microseconds |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates non-blocking fabric architecture with measured bisection bandwidth meeting or exceeding 400 Tbps at full load, with port-to-port latency under 2 microseconds.
2. **Partial Compliance:** Fabric achieves 80-99% of specified bisection bandwidth under full load, or latency marginally exceeds 2 microseconds under sustained congestion.
3. **Non-Compliance:** Fabric cannot sustain 80% of specified bisection bandwidth, or exhibits oversubscription above 1.2:1 at the leaf-to-spine tier.

## Dependencies

- None

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df (800 Gigabit Ethernet)
- OCP Future Technologies — AI Networking Specifications

---

*Author: Example Student*
*Team: Inferencing*
*Date Created: 2026-03-08*
*Last Updated: 2026-03-08*
*Status: Draft*


---

# Training Team Requirements

## RDMA Transport

# Requirement: REQ-TRN-RDMA-001

## Title

Lossless RDMA Transport for Distributed Training Collective Operations

## Requirement Statement

The network infrastructure **SHALL** support lossless RDMA transport across all GPU compute nodes to enable distributed training collective operations (all-reduce, all-gather, reduce-scatter) with zero packet loss at 400 Gbps line rate under sustained full-bandwidth utilization.

## Rationale

Distributed model training at 150,000+ GPU scale relies on tightly synchronized collective communication operations. Any packet loss during all-reduce or all-gather operations causes retransmissions that stall all participating GPUs, leading to exponential degradation of job completion time. The network must guarantee lossless delivery to maintain GPU utilization above 90% during large-scale training runs.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport protocol | RDMA over Converged Ethernet v2 (RoCEv2) or equivalent |
| Packet loss rate | 0% under normal operating conditions |
| Priority Flow Control (PFC) | SHALL be supported on all GPU-facing ports |
| ECN marking threshold | Configurable per-queue, minimum granularity of 1 KB |
| RDMA bandwidth per GPU NIC | Minimum 400 Gbps line rate |
| Maximum RDMA latency (intra-pod) | Shall not exceed 5 microseconds |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates zero packet loss during sustained all-reduce operations across 1,000+ GPU compute nodes at full line rate, with RDMA latency under 5 microseconds intra-pod.
2. **Partial Compliance:** Vendor achieves zero packet loss at 80%+ of line rate, or RDMA latency under 10 microseconds intra-pod with documented congestion management mechanisms.
3. **Non-Compliance:** Any measurable packet loss during steady-state collective operations, or RDMA latency exceeding 10 microseconds intra-pod.

## Dependencies

- None

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 3168 (Explicit Congestion Notification)
- InfiniBand Trade Association — RoCEv2 Specification
- OCP Future Technologies — AI Networking Requirements

---

*Author: Example Student*
*Team: Training*
*Date Created: 2026-03-08*
*Last Updated: 2026-03-08*
*Status: Draft*


---
