# Requirement: REQ-INF-HA-014

## Title

Minimal-Disruption Maintenance Operations

## Requirement Statement

Software upgrades, maintenance events, and node replacements **SHALL** be performed with minimal disruption to production inference services, with no more than 5% reduction in aggregate inference throughput during any planned maintenance window.

## Rationale

Inference services must remain available during maintenance. Unlike training workloads that can be scheduled around maintenance windows, inference services often run 24/7 with continuous client demand. The maintenance process — whether upgrading switch software, replacing a failed transceiver, or rotating GPU nodes — must be engineered to minimize impact on active inference traffic. Draining traffic before maintenance, performing rolling upgrades, and validating before returning to service are essential to maintaining availability.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum throughput reduction | 5% of aggregate inference throughput during planned maintenance |
| Traffic draining | Maintenance target drained of active traffic before work begins |
| Drain time | Traffic drained within 60 seconds of initiating maintenance mode |
| Post-maintenance validation | Device validated before returning to active traffic pool |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Planned maintenance causes no more than 5% aggregate throughput reduction; traffic is drained within 60 seconds; post-maintenance validation is performed before returning to service.
2. **Partial Compliance:** Throughput reduction is between 5% and 15%, or traffic draining exceeds 60 seconds, or post-maintenance validation is not performed.
3. **Non-Compliance:** Planned maintenance causes more than 15% throughput reduction, or maintenance requires full service interruption.

## Dependencies

- REQ-INF-HA-005

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/network-automation-intent.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
