# Requirement: REQ-TRN-EXP-014

## Title

Expansion Work Shall Not Create Unapproved Single Points of Failure

## Requirement Statement

Expansion work **SHALL NOT** create any unapproved single points of failure in the live production environment, including power feeds, cooling paths, network links, or physical access routes serving active GPU compute nodes.

## Rationale

Single points of failure introduced during expansion — such as temporarily consolidating redundant feeds, removing a cooling path for rework, or routing all traffic through a single link — expose production workloads to outages from a single component failure. Any reduction in redundancy must be formally approved, time-limited, and mitigated to protect production availability.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Approval requirement | Any temporary reduction in redundancy requires written approval from operations management before execution |
| Maximum duration | Approved single points of failure **SHALL NOT** persist for more than 8 hours per occurrence |
| Mitigation requirement | Each approved reduction in redundancy **SHALL** have a documented rollback plan executable within 30 minutes |
| Audit trail | 100% of approved temporary redundancy reductions logged with start time, end time, approver, and mitigation plan |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a process that prevents unapproved single points of failure during expansion, limits approved reductions to 8 hours, requires 30-minute rollback plans, and maintains a complete audit trail.
2. **Partial Compliance:** Vendor has a process to manage temporary single points of failure but does not enforce duration limits or rollback requirements.
3. **Non-Compliance:** Vendor expansion plan does not address single points of failure, or permits unapproved reductions in redundancy.

## Dependencies

- REQ-TRN-EXP-004
- REQ-TRN-EXP-011

## References

- Uptime Institute Tier Standard: Topology
- NFPA 70E — Standard for Electrical Safety in the Workplace

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
