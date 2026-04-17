# Requirement: REQ-TRN-PWR-018

## Title

Commissioning Prior to Production and Re-Commissioning for Each Expansion Phase

## Requirement Statement

All power and cooling systems **SHALL** be commissioned using a documented Integrated Systems Testing (IST) procedure prior to the introduction of any production GPU compute load, and **SHALL** be re-commissioned using the same or updated IST procedure for each expansion phase, verifying that new and existing systems operate correctly in the expanded configuration.

## Rationale

Commissioning validates that installed systems perform as designed under realistic load conditions before production workloads depend on them. In a phased buildout, each expansion changes the electrical and thermal balance of the facility. Re-commissioning after each phase ensures that new equipment integrates correctly and that existing systems have not been adversely affected by the expansion. Skipping commissioning risks undetected faults that surface only under production load, causing costly outages.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial commissioning | Completed before any production GPU load |
| Re-commissioning | Required for each expansion phase |
| IST scope — electrical | Utility transfer, UPS operation, generator start and load, automatic transfer switch operation, breaker coordination |
| IST scope — cooling | Chiller/CDU start and load, pump failover, temperature control stability, leak detection verification |
| Load bank testing | Minimum 80% of design capacity for 4 continuous hours |
| Documentation deliverable | Commissioning report with test results, deficiency log, and sign-off |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a documented IST procedure, commits to completing commissioning before production load and re-commissioning for each expansion phase, performs load bank testing at minimum 80% capacity for 4 hours, and delivers a commissioning report with deficiency log and sign-off.
2. **Partial Compliance:** Vendor commits to initial commissioning but does not include re-commissioning for expansion phases, or load bank testing is below 80% capacity or less than 4 hours.
3. **Non-Compliance:** Vendor does not include a commissioning plan, or production load is permitted before commissioning is complete.

## Dependencies

- REQ-TRN-PWR-002
- REQ-TRN-PWR-007
- REQ-TRN-PWR-019

## References

- ASHRAE Guideline 0, The Commissioning Process
- NETA ATS, Acceptance Testing Specifications for Electrical Power Equipment and Systems
- IEEE Std 3007.2, Recommended Practice for the Maintenance of Industrial and Commercial Power Systems
- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
