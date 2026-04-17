# Requirement: REQ-TRN-CAB-027

## Title

High Transceiver Density Support for Large-Scale Training Fabrics

## Requirement Statement

The cabling and optics infrastructure **SHALL** support a minimum transceiver density of 64 transceivers per 1U of switch faceplate, and **SHALL** ensure that thermal, power, and airflow conditions within each rack sustain simultaneous operation of all populated transceivers at full line rate without thermal throttling or shutdown. Total transceiver power dissipation per rack **SHALL NOT** exceed the allocated per-rack power budget.

## Rationale

Large AI training fabrics require thousands of high-speed transceivers operating concurrently across dense switch platforms. If the cabling infrastructure, connector density, or thermal envelope cannot support full transceiver population, the fabric cannot achieve its designed radix and bisection bandwidth. Thermal throttling of transceivers degrades link performance and may trigger link failures during sustained collective operations.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum transceiver density | 64 transceivers per 1U switch faceplate |
| Thermal operating condition | All transceivers at full line rate without throttling |
| Maximum transceiver power per port | 14 W for 800G OSFP transceivers |
| Connector type | OSFP or equivalent high-density form factor |
| Minimum airflow per transceiver slot | Per transceiver manufacturer thermal specifications |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 64 or more transceivers per 1U operating at full line rate with thermal measurements confirming no throttling under sustained load, and total transceiver power within the per-rack budget.
2. **Partial Compliance:** Vendor supports 48 to 63 transceivers per 1U, or full density requires reduced line rate on a subset of ports to meet thermal limits.
3. **Non-Compliance:** Vendor supports fewer than 48 transceivers per 1U, or thermal conditions cause throttling or shutdown at full population.

## Dependencies

- REQ-TRN-CAB-022
- REQ-TRN-CAB-026

## References

- IEEE 802.3df — Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet
- TIA-568 Structured Cabling Standard
- OSFP MSA Specification

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
