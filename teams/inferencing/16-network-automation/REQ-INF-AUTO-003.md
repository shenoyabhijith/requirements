# Requirement: REQ-INF-AUTO-003

## Title

Automated Rollback Within Bounded Recovery Window

## Requirement Statement

The network automation platform **SHALL** support automated rollback of a failed configuration change across up to 100 switches within 5 minutes of failure detection, using transactional commit semantics that guarantee either all targeted devices revert to the prior committed state or the failure is surfaced as a structured event identifying every affected device.

## Rationale

Inference service-level objectives on time-to-first-token cannot tolerate a multi-hour roll-forward fix when a bad push degrades the fabric, so bounded, automated rollback is the primary mitigation rather than a manual secondary step. Transactional commit semantics prevent the fabric from being left in a partially-rolled-back state where some switches run the new configuration and others run the old, which is operationally worse than either endpoint. Without this capability, the safest change cadence is slow enough to materially impact the team ability to ship model and policy updates.

## Category

- **Domain:** Network Automation
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Rollback scope | Up to 100 switches per automated rollback operation |
| Rollback latency | 5 minutes or less from failure detection to restored prior state |
| Transactional guarantee | All targeted devices reverted, or failure reported with affected device list |
| Trigger modes | Automatic on health-check failure; manual via operator action |
| State preservation | Prior committed configuration retained on each device for the duration of the confirmation window |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via lab test, automated rollback of a failed 100-switch change completing within 5 minutes with transactional confirmation that all devices reverted to the prior state.
2. **Partial Compliance:** Vendor provides rollback but scope is limited to fewer than 100 switches, latency exceeds 5 minutes, or rollback is not transactional (partial-state outcomes possible).
3. **Non-Compliance:** Vendor provides no automated rollback; recovery from a failed change requires a manual roll-forward or per-device restoration.

## Dependencies

- REQ-INF-AUTO-001
- REQ-INF-AUTO-002

## References

- RFC 6241 (NETCONF candidate datastore and commit confirmed)
- OpenConfig gNMI Specification
- `research/topics/network-automation-intent.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
