# Requirement: REQ-INF-CAB-007

## Title

Optical Interconnect Performance for Reach, Density, and Service Availability

## Requirement Statement

All optical interconnects in the inference fabric **SHALL** meet the following specifications: minimum per-link data rate of 400 Gbps, bit error rate (BER) not exceeding 1x10^-13 pre-FEC, maximum insertion loss within the IEEE 802.3df channel budget for the specified reach class, and connector return loss of at least 26 dB for single-mode and 20 dB for multimode connections. Transceivers **SHALL** support digital diagnostic monitoring (DDM) with optical power, temperature, and bias current reporting.

## Rationale

Inference services require consistently available, high-quality optical links to maintain low and predictable response latencies. Degraded optics that introduce bit errors or excessive FEC corrections add latency jitter that is directly visible to client-facing inference requests. DDM monitoring enables proactive detection of optic degradation before it causes link failure, supporting high service availability.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-link data rate | 400 Gbps |
| Maximum pre-FEC BER | 1x10^-13 |
| Maximum insertion loss | Per IEEE 802.3df channel budget for reach class |
| Minimum connector return loss (single-mode) | 26 dB |
| Minimum connector return loss (multimode) | 20 dB |
| Digital diagnostic monitoring | Required (optical power, temperature, bias current) |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates all optical interconnects meeting 400 Gbps, pre-FEC BER at or below 1x10^-13, insertion loss within IEEE 802.3df budget, return loss at or above thresholds, and DDM enabled on all transceivers.
2. **Partial Compliance:** Vendor meets data rate and BER requirements but return loss or insertion loss is marginally outside specification on a subset of links, or DDM is available on at least 90% of transceivers.
3. **Non-Compliance:** Vendor cannot demonstrate pre-FEC BER at or below 1x10^-13, or insertion loss exceeds IEEE 802.3df budget, or DDM is not supported.

## Dependencies

- REQ-INF-CAB-001
- REQ-INF-CAB-010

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
