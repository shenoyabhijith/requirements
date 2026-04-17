# Requirement: REQ-INF-COMM-002

## Title

Acceptance Testing Under Steady-State and Burst-Demand Conditions

## Requirement Statement

Acceptance testing **SHALL** verify stable infrastructure operation under both steady-state conditions at 80% of design capacity and burst-demand conditions at 100% of design capacity, sustained for a minimum of 4 hours per condition with all environmental and power parameters remaining within design ranges.

## Rationale

Inference workloads exhibit variable demand patterns, with baseline steady-state operation punctuated by burst periods driven by user traffic spikes. Infrastructure that performs acceptably at steady state may fail during demand bursts when power draw increases, cooling load spikes, and network throughput peaks simultaneously. Testing both conditions ensures the infrastructure can handle the full range of inference operational profiles.

## Category

- **Domain:** Commissioning
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Steady-state test load | 80% of design capacity |
| Burst-demand test load | 100% of design capacity |
| Minimum test duration per condition | 4 hours continuous |
| Power stability | Voltage and current within design tolerance throughout both conditions |
| Thermal stability | Temperature within ASHRAE A1 recommended range (18-27 C) throughout both conditions |
| Pass criteria | Zero alarms, zero derating events, zero manual interventions |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates acceptance testing at both 80% steady-state and 100% burst-demand loads for at least 4 hours each, with all parameters within design range and zero adverse events.
2. **Partial Compliance:** Vendor tests at one load level only, or test duration is less than 4 hours, or minor alarms occur during testing.
3. **Non-Compliance:** Vendor does not perform load-level acceptance testing, or testing is conducted at significantly reduced capacity.

## Dependencies

- REQ-TRN-COMM-006
- REQ-INF-COMM-001

## References

- ASHRAE Guideline 0 — The Commissioning Process
- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- NETA ATS — Acceptance Testing Specifications for Electrical Power Equipment and Systems

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
