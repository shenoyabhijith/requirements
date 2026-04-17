# Requirement: REQ-TRN-CAB-010

## Title

Optical Infrastructure Meeting Reach, Bandwidth, Density, and Reliability Objectives

## Requirement Statement

The optical infrastructure **SHALL** support single-mode and multimode fiber connectivity at speeds of 400 Gbps and 800 Gbps per port, with reach classes sufficient for the facility's backbone distances (up to 2 km for inter-building links and up to 500 m for intra-building backbone), and **SHALL** achieve a minimum link availability of 99.999% per optical circuit under steady-state operation.

## Rationale

GPU interconnect and spine-leaf fabrics require high-bandwidth optical links with reach profiles matched to the physical distances within and between data halls. Specifying reach classes, bandwidth tiers, and reliability targets ensures that the optical plant meets the performance demands of distributed training workloads without introducing bottlenecks or single points of failure at the physical layer.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Supported port speeds | 400 Gbps and 800 Gbps |
| Intra-building backbone reach | Up to 500 m |
| Inter-building backbone reach | Up to 2 km |
| Fiber types | Single-mode (OS2) and multimode (OM4/OM5) as required by reach |
| Minimum link availability | 99.999% per optical circuit |
| Maximum insertion loss budget | Per IEEE 802.3df link budget tables |
| Digital Diagnostic Monitoring | All transceivers SHALL support DDM/DOM for Tx power, Rx power, temperature, voltage, and bias current |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides optical infrastructure supporting 400 Gbps and 800 Gbps at all required reach classes, with documented link budgets per IEEE 802.3df, and demonstrates 99.999% link availability through design redundancy or historical performance data.
2. **Partial Compliance:** Vendor supports 400 Gbps at all reach classes but 800 Gbps only at shorter reaches, or availability target is demonstrated for backbone only.
3. **Non-Compliance:** Vendor cannot support 400 Gbps or 800 Gbps at required reach distances, or provides no availability commitment for optical circuits.

## Dependencies

- REQ-TRN-CAB-011
- REQ-TRN-CAB-016

## References

- IEEE 802.3df (800 Gbps Ethernet physical layer specifications)
- IEEE 802.3bs (400 Gbps Ethernet physical layer specifications)
- TIA-568 Structured Cabling Standard (fiber performance specifications)
- IEC 61300 Series (fiber optic interconnecting devices and passive components)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
