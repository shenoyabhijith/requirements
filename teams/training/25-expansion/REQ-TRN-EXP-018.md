# Requirement: REQ-TRN-EXP-018

## Title

Expansion of Training Power, Cooling, and Pathways Aligned with Cluster Growth

## Requirement Statement

Expansion of training power distribution, cooling capacity, and cable pathways **SHALL** be aligned with and completed in advance of each training cluster growth increment, ensuring that infrastructure capacity is available before GPU compute nodes are installed.

## Rationale

Installing GPU compute nodes before the supporting power, cooling, and pathway infrastructure is ready creates idle capital expenditure and scheduling conflicts. Misalignment between infrastructure readiness and compute deployment can also force temporary configurations that reduce reliability. Pre-staging infrastructure ensures that each cluster growth increment can be commissioned and placed into service immediately upon compute installation.

## Category

- **Domain:** Expansion
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Infrastructure lead time | Power, cooling, and pathway infrastructure **SHALL** be commissioned at least 10 business days before GPU compute node installation begins |
| Power headroom | Delivered power capacity **SHALL** exceed the planned compute load by at least 15% to accommodate startup transients and ancillary loads |
| Cooling headroom | Delivered cooling capacity **SHALL** exceed the planned heat rejection load by at least 15% |
| Pathway capacity | Cable pathways **SHALL** provide at least 30% spare capacity after the planned increment is fully cabled |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that power, cooling, and pathway infrastructure is commissioned at least 10 business days before compute installation, with power and cooling headroom of at least 15% and pathway spare capacity of at least 30%.
2. **Partial Compliance:** Vendor aligns infrastructure with compute deployment but does not meet lead-time or headroom thresholds.
3. **Non-Compliance:** Vendor installs compute before infrastructure is commissioned, or does not plan infrastructure alignment with cluster growth.

## Dependencies

- REQ-TRN-EXP-005
- REQ-TRN-EXP-017

## References

- ASHRAE TC 9.9 — Thermal Guidelines for Data Processing Environments
- NFPA 70 — National Electrical Code

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
