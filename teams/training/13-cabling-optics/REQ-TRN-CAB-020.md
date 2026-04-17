# Requirement: REQ-TRN-CAB-020

## Title

As-Built Drawings and Cable Management Records for All Installed Cabling

## Requirement Statement

The vendor **SHALL** deliver complete as-built drawings and cable management records for all installed cabling within 30 days of each deployment phase completion, including pathway routing diagrams, fiber strand assignments, patch panel port maps, cable labels, and test results, in both electronic (CAD/BIM-compatible) and printable formats.

## Rationale

Accurate as-built documentation is essential for ongoing operations, capacity planning, and troubleshooting in a facility with tens of thousands of cable connections. Without current records, operators cannot efficiently trace circuits, plan expansions, or verify that installed cabling matches the design intent. Incomplete documentation extends mean time to repair and increases the risk of errors during maintenance, directly impacting GPU availability for training workloads.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Delivery timeline | Within 30 days of each deployment phase completion |
| Required deliverables | Pathway routing diagrams, fiber strand maps, patch panel port maps, cable labels, test results |
| Electronic format | CAD/BIM-compatible (DWG, RVT, or equivalent) |
| Printable format | PDF at minimum 1:100 scale for floor plans |
| Test result documentation | Optical loss test results for every fiber link per TIA-568 |
| Record update requirement | Updated within 30 days of any subsequent change |
| Machine-readable format | Cable records available in CSV, JSON, or API-queryable database |
| Ownership mapping | Each cable and pathway mapped to operational ownership boundary |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor delivers all specified as-built documentation within 30 days of each phase, in both electronic and printable formats, including optical loss test results for every link, and commits to updating records within 30 days of any change.
2. **Partial Compliance:** Vendor delivers documentation within 60 days, or provides most deliverables but omits fiber strand maps or test results for some links.
3. **Non-Compliance:** Vendor does not provide as-built documentation, delivers it more than 60 days after phase completion, or provides only partial records without test results.

## Dependencies

- REQ-TRN-CAB-015

## References

- TIA-606 Administration Standard for Telecommunications Infrastructure
- TIA-568 Structured Cabling Standard (testing requirements)
- ISO/IEC 14763-3 (optical fiber cabling testing)
- ISO/IEC 14763-2 (planning and installation of cabling)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
