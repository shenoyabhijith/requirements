# Requirement: REQ-TRN-CAB-035

## Title

Documentation for Topology Mapping, Optic Assignments, Route Records, and Fault-Domain Alignment

## Requirement Statement

The vendor **SHALL** deliver as-built documentation that includes: a complete fiber topology map showing every optical path from source to destination, a transceiver assignment table listing optic type, wavelength, serial number, and port location for every installed transceiver, physical route records for every cable pathway segment, and a fault-domain map that aligns each pathway with the pods, racks, switches, and GPU compute nodes it serves. All documentation **SHALL** be delivered in both machine-readable format (CSV or JSON) and human-readable diagram format, and **SHALL** be updated within 5 business days of any physical plant change.

## Rationale

Effective operations and rapid fault resolution at 20,000-GPU scale require complete, accurate documentation of the physical optical infrastructure. Without topology maps, optic assignment records, route documentation, and fault-domain alignment, operators cannot efficiently diagnose failures, plan maintenance windows, or assess the impact of physical plant changes on training workloads.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Fiber topology map | Complete source-to-destination path for every optical link |
| Transceiver assignment table | Optic type, wavelength, serial number, port location |
| Physical route records | Per-segment pathway documentation |
| Fault-domain map | Pathway-to-pod/rack/switch/GPU alignment |
| Delivery formats | Machine-readable (CSV or JSON) and human-readable diagrams |
| Update latency after physical change | 5 business days maximum |

## Compliance Criteria

1. **Full Compliance:** Vendor delivers all four documentation components in both machine-readable and diagram formats, covering 100% of installed optical paths and transceivers, with a documented update process that meets the 5-business-day latency.
2. **Partial Compliance:** Vendor delivers at least three of four documentation components, or coverage is between 90% and 99% of installed paths, or update latency is between 5 and 10 business days.
3. **Non-Compliance:** Vendor delivers fewer than three documentation components, coverage is below 90%, or no documented update process exists.

## Dependencies

- REQ-TRN-CAB-030
- REQ-TRN-CAB-034

## References

- TIA-606 Administration Standard for Telecommunications Infrastructure
- TIA-568 Structured Cabling Standard
- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
