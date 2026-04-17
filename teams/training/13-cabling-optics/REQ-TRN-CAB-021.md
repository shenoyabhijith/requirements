# Requirement: REQ-TRN-CAB-021

## Title

High-Bandwidth Low-Latency East-West Cabling for Distributed GPU Clusters

## Requirement Statement

The cabling infrastructure **SHALL** provide east-west optical interconnects between all GPU compute nodes within and across pods that sustain a minimum per-link data rate of 400 Gbps with a maximum end-to-end fiber-induced latency of 5 nanoseconds per meter, and **SHALL** ensure that no east-west link path exceeds 100 meters within a pod or 500 meters between pods without optical amplification or signal regeneration.

## Rationale

Distributed training workloads rely on frequent collective operations such as all-reduce and all-gather that generate high-volume east-west traffic between GPU compute nodes. Excessive cabling latency or insufficient per-link bandwidth degrades collective operation throughput, extends job completion time, and reduces GPU utilization. Specifying quantitative link-rate and latency limits ensures the physical plant does not become a bottleneck for scale-out training communication.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-link data rate | 400 Gbps |
| Maximum intra-pod link distance | 100 meters |
| Maximum inter-pod link distance | 500 meters |
| Maximum fiber-induced latency | 5 ns/m (single-mode fiber) |
| Supported media types | Single-mode and multimode optical fiber per IEEE 802.3df |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates an east-west cabling design where every GPU-to-GPU and leaf-to-spine link meets or exceeds 400 Gbps, all intra-pod links are within 100 meters, all inter-pod links are within 500 meters, and measured fiber-induced latency does not exceed 5 ns/m.
2. **Partial Compliance:** Vendor meets bandwidth requirements but a subset of links exceeds the specified distance or latency limits, or requires signal regeneration within the stated reach.
3. **Non-Compliance:** Vendor cannot demonstrate 400 Gbps per-link east-west capacity, or the cabling design introduces latency or distance constraints that require active signal regeneration within pod boundaries.

## Dependencies

- REQ-TRN-CAB-022
- REQ-TRN-CAB-026

## References

- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
