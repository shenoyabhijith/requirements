# Requirement: REQ-TRN-PWR-032

## Title

Modular Repeatable Power and Cooling Expansion from 20,000 to 30,000 GPUs

## Requirement Statement

The power and cooling infrastructure **SHALL** support modular, repeatable expansion from 20,000 GPUs to a minimum of 30,000 GPUs using standardized building blocks, where each expansion increment **SHALL** be deployable without interrupting existing training workloads and **SHALL** be commissioned and operational within 90 days of physical equipment delivery.

## Rationale

Training cluster growth must be incremental and predictable to avoid lengthy construction projects that delay capacity availability. Modular expansion using repeatable power and cooling building blocks reduces design time, enables parallel construction, and ensures that each increment matches the proven performance of existing infrastructure. Non-disruptive expansion protects in-progress training jobs that may run for weeks.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Expansion range | From 20,000 to a minimum of 30,000 GPUs |
| Expansion increment | Standardized building blocks (pod or hall-sized modules) |
| Commissioning timeline | Operational within 90 days of equipment delivery per module |
| Impact on existing workloads | Zero interruption to running training jobs during expansion |
| Infrastructure pre-provisioning | Electrical feeders, coolant headers, and control system capacity **SHALL** be pre-provisioned for full 30,000 GPU deployment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates modular expansion plan with standardized building blocks, pre-provisioned infrastructure for 30,000 GPUs, 90-day commissioning per module, and zero-interruption expansion validated by procedure documentation.
2. **Partial Compliance:** Vendor supports modular expansion but commissioning exceeds 90 days, or some infrastructure elements require modification to existing systems during expansion.
3. **Non-Compliance:** Vendor expansion plan requires custom engineering per increment, interrupts existing workloads, or does not support growth to 30,000 GPUs.

## Dependencies

- REQ-TRN-PWR-024
- REQ-TRN-PWR-026

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- IEEE 3006.5 — Recommended Practice for the Design of Power Systems Supplying Lighting Systems in Commercial and Industrial Facilities
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
