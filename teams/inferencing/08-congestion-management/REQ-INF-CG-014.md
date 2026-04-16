# Requirement: REQ-INF-CG-014

## Title

PFC Deadlock Prevention for Inference RDMA Traffic

## Requirement Statement

The congestion management design **SHALL** include PFC deadlock prevention mechanisms for inference RDMA traffic, with PFC watchdog timers configured on 100% of lossless-enabled ports and capable of detecting and mitigating a stuck PFC condition within 500 milliseconds.

## Rationale

PFC deadlock occurs when circular buffer dependencies across multiple switches cause all switches in the cycle to pause each other indefinitely — no traffic flows on any of the affected ports. In inference environments where RDMA coexists with frontend HTTP/gRPC traffic on shared leaf switches, the risk of PFC deadlock is higher because traffic patterns are less predictable than in training-only fabrics. A PFC watchdog timer detects when a port has been paused for an abnormally long time and breaks the deadlock by draining or dropping the stuck queue, sacrificing some packets to restore forwarding for all other traffic.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC watchdog coverage | Configured on 100% of lossless-enabled ports |
| Detection time | PFC watchdog detects stuck condition within 500 milliseconds |
| Mitigation action | Automatic queue drain or PFC disable on the stuck port within 100 milliseconds of detection |
| Alert generation | Alert generated within 10 seconds of PFC watchdog activation |
| False positive prevention | Watchdog timer configurable between 100 and 500 milliseconds to avoid false triggers during normal PFC operation |
| Recovery | Port automatically restored to normal PFC operation after the deadlock condition clears |

## Compliance Criteria

1. **Full Compliance:** PFC watchdog configured on 100% of lossless ports; detection within 500 milliseconds; automatic mitigation within 100 milliseconds; alert within 10 seconds; timer is configurable; automatic recovery after deadlock clears.
2. **Partial Compliance:** PFC watchdog is configured but detection exceeds 500 milliseconds (up to 1 second), or not all lossless ports are covered, or alerting exceeds 10 seconds.
3. **Non-Compliance:** No PFC deadlock prevention mechanism is deployed, or PFC storms are undetected and unmitigated.

## Dependencies

- REQ-TRN-CG-002
- REQ-INF-RDMA-004

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
