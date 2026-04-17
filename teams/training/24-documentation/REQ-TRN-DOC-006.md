# Requirement: REQ-TRN-DOC-006

## Title

Cable, Patching, Optic, and Pathway Assignment Records

## Requirement Statement

Cable records, patching records, optic assignments, and pathway assignments **SHALL** be documented and maintained for 100% of installed cabling infrastructure, with each record uniquely identified and traceable from source to destination.

## Rationale

In a facility with 20,000 GPUs, the cabling infrastructure consists of tens of thousands of individual connections spanning copper, fiber, and power circuits. Without complete and traceable cable and patching records, troubleshooting a single failed link can require hours of physical tracing. Maintained records enable rapid fault isolation, safe maintenance, and accurate capacity planning for expansion.

## Category

- **Domain:** Documentation
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Record coverage | 100% of installed cables, patch connections, optic modules, and pathway assignments |
| Traceability | Each record **SHALL** include source endpoint, destination endpoint, pathway route, cable type, and unique identifier |
| Optic records | Each optic assignment **SHALL** include module type, wavelength, reach rating, and installed location |
| Update latency | Records **SHALL** be updated within 5 business days of any infrastructure change |
| Cable map format | Cable records available in CAD/BIM-compatible and machine-readable (CSV/JSON) formats |
| Topology alignment | Cable documentation aligned with network topology, fault domains, and pod architecture |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Cable, patching, optic, and pathway records cover 100% of installed infrastructure, each record includes all required fields, and a documented update process ensures changes are recorded within 5 business days.
2. **Partial Compliance:** Records cover at least 95% of installed infrastructure, or update process exists but exceeds the 5-business-day target.
3. **Non-Compliance:** Records cover less than 95% of installed infrastructure, or no structured update process is defined.

## Dependencies

- REQ-TRN-DOC-005
- REQ-TRN-DOC-007

## References

- BICSI-002 Data Center Design and Implementation Best Practices
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
