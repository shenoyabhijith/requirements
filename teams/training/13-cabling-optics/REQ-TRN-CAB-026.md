# Requirement: REQ-TRN-CAB-026

## Title

Optical Interconnect Performance for Bandwidth, Latency, and Signal Integrity

## Requirement Statement

All optical interconnects within the training fabric **SHALL** meet the following performance thresholds: minimum data rate of 400 Gbps per lane for 800 Gbps aggregate links, bit error rate (BER) not exceeding 1x10^-13 pre-FEC, maximum insertion loss within the IEEE 802.3df channel budget for the specified reach, and maximum connector return loss of 26 dB for single-mode and 20 dB for multimode connections.

## Rationale

Training workloads depend on lossless, low-latency communication for collective operations. Optical interconnects that fail to meet signal integrity thresholds introduce bit errors, trigger FEC corrections that add latency, and may cause link flaps that disrupt multi-node training jobs. Specifying BER, insertion loss, and return loss limits ensures each optical path delivers reliable, deterministic performance.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-lane data rate | 400 Gbps (for 800G aggregate links) |
| Maximum pre-FEC BER | 1x10^-13 |
| Maximum insertion loss | Per IEEE 802.3df channel budget for reach class |
| Minimum connector return loss (single-mode) | 26 dB |
| Minimum connector return loss (multimode) | 20 dB |
| Supported wavelengths | Per IEEE 802.3df specifications |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates all optical interconnects meeting 400 Gbps per lane, pre-FEC BER at or below 1x10^-13, insertion loss within IEEE 802.3df channel budget, and connector return loss at or above specified thresholds for the fiber type.
2. **Partial Compliance:** Vendor meets data rate and BER requirements but a subset of connectors or paths exceed insertion loss budget by up to 0.5 dB, or return loss falls short by up to 2 dB.
3. **Non-Compliance:** Vendor cannot demonstrate pre-FEC BER at or below 1x10^-13, or insertion loss exceeds the IEEE 802.3df channel budget, or return loss is below 22 dB for single-mode connections.

## Dependencies

- REQ-TRN-CAB-021
- REQ-TRN-CAB-028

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
