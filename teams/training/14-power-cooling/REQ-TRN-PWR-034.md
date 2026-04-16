# Requirement: REQ-TRN-PWR-034

## Title

Concurrent or Controlled Maintenance Support per Training Availability Objectives

## Requirement Statement

The power and cooling infrastructure **SHALL** support concurrent maintenance of any single power feed, cooling unit, or distribution component without reducing aggregate cooling or power capacity below the level required to sustain all active training workloads, and **SHALL** provide documented maintenance procedures with expected capacity impact for every maintainable component.

## Rationale

Multi-day training jobs cannot tolerate unplanned interruptions for routine maintenance. The infrastructure must allow concurrent maintenance — performing repairs or replacements while the system remains fully operational — to meet training availability objectives. Without concurrent maintenance capability, every maintenance window becomes a forced training job checkpoint or restart, wasting GPU-hours and extending time-to-model-completion.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Concurrent maintenance scope | Any single power feed, cooling unit, UPS module, or distribution component |
| Capacity during maintenance | Aggregate capacity **SHALL NOT** drop below 100% of active training workload requirement |
| Maintenance documentation | Written procedures with expected capacity impact for every maintainable component |
| Maintenance notification | Minimum 24-hour advance notification for planned maintenance affecting capacity margins |
| Maximum maintenance window | No single maintenance activity **SHALL** reduce capacity margins for more than 4 hours |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates concurrent maintenance capability for all single components without reducing capacity below active workload requirements, with complete maintenance procedures and capacity impact documentation.
2. **Partial Compliance:** Vendor supports concurrent maintenance for some components but not all, or capacity drops below active workload requirements during some maintenance activities.
3. **Non-Compliance:** Vendor cannot perform maintenance without reducing capacity below active workload requirements, or lacks maintenance procedure documentation.

## Dependencies

- REQ-TRN-PWR-025
- REQ-TRN-PWR-031

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers (Tier III/IV concurrent maintainability)
- NFPA 70 — National Electrical Code
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
