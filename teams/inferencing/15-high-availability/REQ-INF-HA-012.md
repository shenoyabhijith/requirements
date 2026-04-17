# Requirement: REQ-INF-HA-012

## Title

Active-Active Design Support

## Requirement Statement

The inference environment **SHOULD** support active-active designs where practical, with all redundant components actively serving traffic rather than standing idle in standby.

## Rationale

Active-standby designs waste 50% of deployed capacity under normal conditions — the standby component consumes power and rack space but serves no traffic. Active-active designs use all deployed capacity at all times, improving resource efficiency and reducing the per-request load on each component. When a failure occurs, the remaining active components absorb the additional load rather than a cold standby needing to spin up. For inference serving where GPU compute is expensive, maximizing utilization of all deployed resources directly reduces cost per inference.

## Category

- **Domain:** High Availability
- **Priority:** Medium
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Active-active scope | Load balancers, gateway devices, and GPU backend pools |
| Traffic distribution | All active instances serving traffic under normal conditions |
| Failure absorption | Surviving instances absorb failed instance's load within 5 seconds |
| Capacity headroom | Each active instance operates at no more than 80% capacity to absorb failover load |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Load balancers, gateways, and backend pools operate in active-active mode; all instances serve traffic; surviving instances absorb failover load within 5 seconds; each instance operates at 80% or less capacity under normal conditions.
2. **Partial Compliance:** Active-active is implemented for some components but others remain active-standby, or instances operate above 80% capacity leaving insufficient failover headroom.
3. **Non-Compliance:** All redundant components operate in active-standby mode, or active-active is not supported.

## Dependencies

- REQ-INF-HA-002

## References

- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
