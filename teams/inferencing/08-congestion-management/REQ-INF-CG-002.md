# Requirement: REQ-INF-CG-002

## Title

PFC Watchdog Timer for Inference Fabric Pause Storm Recovery

## Requirement Statement

The network infrastructure **SHALL** implement a PFC watchdog mechanism on all backend switch ports that automatically detects a sustained PFC pause condition and disables PFC on the affected port when the pause persists beyond a configurable threshold of 100 milliseconds or less, generating an alert to the network management system within 1 second of activation.

## Rationale

A single misbehaving GPU compute node can issue continuous PFC pause frames that freeze the RDMA model-parallel inference queue on its connected switch port; unlike training workloads where a paused port degrades throughput over seconds, an inference pause storm directly blocks response delivery for all in-flight user requests on the affected fabric tier, causing time-to-first-token (TTFT) to spike to seconds and violating user-facing SLAs. Automatic watchdog recovery bounds the impact to the misbehaving port within the configured timeout, restoring inference request flow without requiring operator intervention during an active SLA breach. The management alert enables rapid identification and remediation of the misbehaving GPU compute node before the port is re-enabled.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Watchdog timeout (configurable maximum) | ≤ 100 milliseconds |
| Scope of enforcement | 100% of PFC-enabled ports on ToR, leaf, and spine backend switches |
| Action on timeout | Disable PFC on affected port and restore traffic forwarding |
| Alert on activation | Management system notification generated within 1 second of watchdog trigger |
| Watchdog re-enable policy | Configurable automatic or manual re-enable after pause storm clears |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test that injecting a continuous PFC pause stream on a backend port triggers the watchdog within the configured timeout (≤ 100 ms), disables PFC on that port, restores inference request forwarding on unaffected ports, and generates a management alert within 1 second; watchdog timeout is operator-configurable.
2. **Partial Compliance:** Vendor implements a PFC watchdog but the minimum configurable timeout exceeds 100 milliseconds, the watchdog is not available on all backend switch tiers, or no management alert is generated upon activation.
3. **Non-Compliance:** Vendor does not implement a PFC watchdog mechanism, or the mechanism requires manual operator intervention to detect and clear pause storms rather than operating automatically within the specified timeout.

## Dependencies

- REQ-INF-CG-001 (ECN thresholds — watchdog is the last-resort backstop when ECN-based rate control is insufficient to prevent queue saturation)

## References

- IEEE 802.1Qbb (Priority-based Flow Control — PFC pause frame behavior and per-priority scope)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
