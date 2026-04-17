# Requirement: REQ-TRN-MAINT-017

## Title

Maintenance Boundary Alignment with Fault Domains

## Requirement Statement

Maintenance boundaries **SHALL** align with pod, row, or hall fault domains so that every maintenance action affects at most one fault domain, with boundary definitions documented and reviewed at least semi-annually.

## Rationale

Training workloads depend on fault domain isolation to contain failures and limit blast radius. If maintenance boundaries do not align with fault domains, a maintenance action intended for one domain may inadvertently affect shared infrastructure serving another domain, causing checkpoint failures and job restarts across multiple training jobs.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Boundary alignment | Pod, row, or hall fault domain boundaries |
| Maximum affected domains per action | 1 fault domain |
| Boundary review frequency | At least semi-annually |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Maintenance boundaries are documented and align precisely with pod, row, or hall fault domains, every maintenance action affects at most one fault domain, and boundary definitions are reviewed at least semi-annually.
2. **Partial Compliance:** Most maintenance boundaries align with fault domains but specific shared infrastructure elements cross boundaries with documented mitigations.
3. **Non-Compliance:** Maintenance boundaries do not align with fault domains, or boundary definitions are not documented.

## Dependencies

- REQ-TRN-MAINT-005
- REQ-TRN-MAINT-009

## References

- ISO 22237-1 Information Technology (Data Centre Facilities and Infrastructures)
- Uptime Institute Tier Standard: Topology

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
