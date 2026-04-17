# Requirement: REQ-INF-CAB-001

## Title

Predictable Cabling for Inference GPU, Service Layer, Storage, and Client Communication

## Requirement Statement

The cabling infrastructure **SHALL** provide deterministic optical connectivity between inference GPU compute nodes, service-layer switches, storage fabric ports, and client-facing network tiers, with maximum end-to-end cable-induced latency variation not exceeding 10% across any set of parallel paths within the same connectivity tier. Each tier **SHALL** sustain a minimum per-link data rate of 400 Gbps.

## Rationale

Inference workloads serve latency-sensitive client requests and require predictable communication between GPUs, service-layer components, and storage. Excessive cable-induced latency variation across parallel paths creates uneven response times, increases tail latency for client requests, and complicates load-balancing across inference GPU pools. Deterministic cabling ensures consistent, predictable service delivery.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-link data rate | 400 Gbps |
| Maximum latency variation across parallel paths | 10% within the same tier |
| Connectivity tiers covered | GPU-to-leaf, service-layer, storage-to-fabric, client-facing |
| Supported media types | Single-mode and multimode optical fiber per IEEE 802.3df |
| Maximum intra-pod link distance | 100 meters |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates deterministic optical connectivity across all four tiers with per-link rates at or above 400 Gbps and measured latency variation within 10% across parallel paths in each tier.
2. **Partial Compliance:** Vendor meets bandwidth requirements but latency variation is between 10% and 20% in one or two tiers, or one tier uses a lower data rate with documented justification.
3. **Non-Compliance:** Vendor cannot demonstrate 400 Gbps per-link capacity, or latency variation exceeds 20% in any tier, or connectivity to one or more tiers is undefined.

## Dependencies

- REQ-INF-CAB-003
- REQ-INF-CAB-007

## References

- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
