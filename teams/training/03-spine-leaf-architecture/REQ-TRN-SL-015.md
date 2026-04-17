# Requirement: REQ-TRN-SL-015

## Title

Network Equipment Spaces Sized for 30,000-GPU Growth

## Requirement Statement

All network equipment spaces **SHALL** provide adequate power capacity, cooling capacity, physical clearance, and structured cabling support for the full 30,000-GPU buildout, with a minimum of 20% reserve capacity beyond the 30,000-GPU power and cooling requirements.

## Rationale

Network switches at scale consume significant power and generate substantial heat. Equipment spaces that are undersized for the full buildout will require costly and disruptive facility modifications during expansion phases. Pre-sizing power, cooling, and physical space ensures that new spine and leaf switches can be installed during expansion without facility construction in occupied rooms, which would endanger active equipment and disrupt running workloads.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Power capacity sizing | Full 30,000-GPU switch complement plus 20% reserve |
| Cooling capacity sizing | Full 30,000-GPU switch heat dissipation plus 20% reserve |
| Rack unit availability | Sufficient for all switches, patch panels, and cable management at full buildout |
| Physical clearance | Minimum 1200 mm front and rear clearance for airflow and maintenance access |
| Structured cabling support | Overhead and underfloor pathways sized per REQ-TRN-SL-009 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides equipment space designs with power, cooling, rack space, and clearance sized for the full 30,000-GPU buildout plus 20% reserve, documented in facility drawings with load calculations.
2. **Partial Compliance:** Vendor sizes equipment spaces for the full buildout but provides less than 20% reserve, or clearance is below 1200 mm in some locations with documented justification.
3. **Non-Compliance:** Vendor sizes equipment spaces only for the initial 20,000-GPU deployment, requiring facility modifications for expansion.

## Dependencies

- REQ-TRN-SL-002
- REQ-TRN-SL-009

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- ASHRAE TC 9.9 (Thermal Guidelines for Data Processing Environments)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
