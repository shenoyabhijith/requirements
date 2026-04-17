# Requirement: REQ-TRN-MAINT-004

## Title

Service Access Provisions for Power, Cooling, Cabling, and Monitoring

## Requirement Statement

Power distribution, cooling systems, structured cabling, and monitoring infrastructure **SHALL** include dedicated access provisions that permit safe serviceability without requiring removal of unrelated equipment, with access points reachable within 5 minutes from designated maintenance staging areas.

## Rationale

In a 20,000-GPU facility, power, cooling, cabling, and monitoring systems are tightly integrated. If service access to one system requires disassembly of another, maintenance windows extend, error risk increases, and unrelated workloads may be disrupted. Dedicated access provisions reduce mean time to repair and protect GPU utilization during maintenance events.

## Category

- **Domain:** Maintainability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Access time from staging area | 5 minutes or less to any service point |
| Systems requiring access provisions | Power distribution, cooling, structured cabling, monitoring |
| Access independence | No removal of unrelated equipment required for service access |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Design demonstrates dedicated access provisions for all four system types, with documented access paths from staging areas reachable within 5 minutes, and no cross-system disassembly required.
2. **Partial Compliance:** Access provisions exist for most systems but one or more systems require partial disassembly of unrelated equipment or access times exceed 5 minutes.
3. **Non-Compliance:** Service access to power, cooling, cabling, or monitoring requires removal of unrelated equipment, or access paths are not documented.

## Dependencies

- REQ-TRN-MAINT-003

## References

- ASHRAE TC 9.9 Thermal Guidelines for Data Processing Environments
- BICSI 002 Data Center Design and Implementation Best Practices

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
