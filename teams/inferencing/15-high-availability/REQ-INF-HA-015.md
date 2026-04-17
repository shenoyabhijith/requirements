# Requirement: REQ-INF-HA-015

## Title

Rolling Maintenance Without Full Service Interruption

## Requirement Statement

The environment **SHOULD** support rolling maintenance that upgrades or services components sequentially without requiring full service interruption, maintaining at least 90% of inference serving capacity at all times during the maintenance window.

## Rationale

Full-service maintenance windows are incompatible with 24/7 inference serving. Rolling maintenance — upgrading one device or rack at a time while the rest continue serving — ensures that inference capacity is never fully removed. By maintaining at least 90% of serving capacity throughout the window, client-facing SLAs can be met even during extended maintenance operations that span multiple devices or racks.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum capacity during maintenance | 90% of normal inference serving capacity maintained at all times |
| Rolling unit | One device, one rack, or one pod at a time (configurable by operator) |
| Sequencing | Next unit not started until previous unit is validated and returned to service |
| ISSU support | Network devices SHOULD support In-Service Software Upgrade (ISSU) or equivalent hitless upgrade where available |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Rolling maintenance is supported with at least 90% capacity maintained; sequential upgrade with validation between units; ISSU or equivalent supported where the platform allows.
2. **Partial Compliance:** Rolling maintenance is supported but capacity drops below 90% during some phases, or sequential validation is not enforced.
3. **Non-Compliance:** Maintenance requires full service interruption, or rolling maintenance is not supported.

## Dependencies

- REQ-INF-HA-014

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/network-automation-intent.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
