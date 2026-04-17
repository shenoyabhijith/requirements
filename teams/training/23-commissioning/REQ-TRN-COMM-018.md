# Requirement: REQ-TRN-COMM-018

## Title

Integrated Testing of Fault Domain Behavior

## Requirement Statement

Integrated testing **SHALL** confirm that fault domains behave as designed during simulated failure events, with failures contained within the intended domain boundary and no propagation to adjacent domains, verified for at least 3 distinct failure scenarios per fault domain.

## Rationale

Training clusters are organized into fault domains so that a failure in one domain does not disrupt jobs running in another. If fault isolation boundaries are not validated during commissioning, a single power, cooling, or connectivity failure can cascade across domains and abort training jobs on thousands of GPUs. Integrated testing of fault domain behavior confirms that the design intent for blast-radius containment is achieved in the as-built facility.

## Category

- **Domain:** Commissioning
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Failure scenarios per domain | At least 3 distinct scenarios (e.g., power loss, cooling loss, connectivity loss) |
| Containment verification | Zero fault propagation beyond designed domain boundary |
| Domain types tested | Power domains, cooling zones, network fault domains |
| Monitoring during test | Real-time monitoring of all adjacent domains during each failure scenario |
| Recovery verification | Affected domain recovers within documented recovery time objective |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates integrated fault domain testing with at least 3 scenarios per domain, zero cross-domain propagation, and documented recovery within objectives.
2. **Partial Compliance:** Vendor tests fault domains but with fewer than 3 scenarios, or does not monitor adjacent domains during testing.
3. **Non-Compliance:** Vendor does not test fault domain behavior during commissioning, or fault domain boundaries are not defined.

## Dependencies

- REQ-TRN-COMM-004
- REQ-TRN-COMM-009

## References

- ASHRAE Guideline 0 (The Commissioning Process)
- NETA ATS (Acceptance Testing Specifications for Electrical Power Equipment and Systems)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
