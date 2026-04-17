# Requirement: REQ-INF-MAINT-002

## Title

Maintenance Boundary Alignment with Service Blocks and Ownership Boundaries

## Requirement Statement

Maintenance boundaries **SHALL** align with service blocks and operational ownership boundaries so that every maintenance action affects at most one service block, with boundary definitions documented and reviewed at least semi-annually.

## Rationale

Inference services are organized into service blocks with distinct operational ownership. If maintenance boundaries cross service block or ownership boundaries, a single maintenance action may disrupt services managed by different teams, complicate coordination, and increase the risk of unintended service impact. Aligned boundaries simplify maintenance planning and reduce coordination overhead.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Boundary alignment | Service blocks and operational ownership boundaries |
| Maximum affected service blocks per action | 1 service block |
| Boundary review frequency | At least semi-annually |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Maintenance boundaries align with service blocks and operational ownership boundaries, every maintenance action affects at most one service block, and boundary definitions are documented and reviewed semi-annually.
2. **Partial Compliance:** Most maintenance boundaries align with service blocks but specific shared infrastructure elements cross boundaries with documented mitigations.
3. **Non-Compliance:** Maintenance boundaries do not align with service blocks or ownership boundaries, or boundary definitions are not documented.

## Dependencies

- None

## References

- ISO 22237-1 Information Technology (Data Centre Facilities and Infrastructures)
- Uptime Institute Tier Standard: Topology

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
