# Requirement: REQ-TRN-CG-002

## Title

PFC Watchdog Timer for Pause Storm Mitigation

## Requirement Statement

The network infrastructure **SHALL** implement a PFC watchdog timer on every leaf and spine switch port carrying lossless traffic, with a configurable detection interval (range 100 ms to 500 ms, granularity of 10 ms or finer), that automatically disables PFC or drains the offending queue within 100 ms of detecting a sustained pause condition, and generates an alert to the network management system within 1 second of taking remedial action.

## Rationale

PFC pause frames can propagate hop-by-hop through a Clos fabric when a single endpoint or port enters a sustained pause state, creating a pause storm that stalls all flows sharing the affected priority across multiple switches. In large-scale training deployments with 20,000 GPUs executing synchronized collective operations, an uncontrolled pause storm can halt thousands of GPU compute nodes simultaneously, causing widespread job completion time degradation that far exceeds the impact of the original congestion event. A watchdog timer bounds the duration and blast radius of pause storms by automatically breaking the pause propagation chain and alerting operators for root-cause investigation.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Detection interval range | 100 ms to 500 ms, configurable in increments of 10 ms or finer |
| Remediation action | Automatic disable of PFC on the offending queue or drain of the paused queue, selectable per port |
| Remediation latency | Within 100 ms of watchdog detection trigger |
| Alert generation | Event notification to the network management system within 1 second of remedial action |
| Scope | All leaf and spine switch ports with PFC enabled on lossless traffic priorities |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates PFC watchdog enabled on all lossless-priority ports, with detection interval configurable in 10 ms increments across the specified range, automatic remediation (PFC disable or queue drain) completing within 100 ms of detection, and event alerts delivered to a management system within 1 second. Compliance is verified by inducing a sustained PFC pause condition and confirming the watchdog triggers, remediates, and alerts within the specified time bounds.
2. **Partial Compliance:** Vendor supports PFC watchdog but with a fixed (non-configurable) detection interval, coarser granularity than 10 ms, remediation latency exceeding 100 ms, or alerts that require manual log inspection rather than automatic event notification.
3. **Non-Compliance:** Vendor does not support a PFC watchdog timer, or the switch has no mechanism to automatically detect and break sustained PFC pause conditions on lossless-priority ports.

## Dependencies

- REQ-TRN-CG-001

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — The Addition of Explicit Congestion Notification (ECN) to IP
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-03-13*
*Last Updated: 2026-03-13*
*Status: Draft*
