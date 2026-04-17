# Requirement: REQ-TRN-CG-007

## Title

Per-Queue Congestion Counter Export at Sub-5-Second Intervals

## Requirement Statement

The network infrastructure **SHALL** export per-port, per-queue congestion counters — including PFC frames transmitted, PFC frames received, ECN-marked packets, tail-drop packets, and peak queue depth — for all leaf and spine switch ports carrying lossless traffic, at configurable intervals of 5 seconds or less with a minimum configurable interval of 1 second.

## Rationale

Operators cannot verify that ECN thresholds, PFC watchdog timers, and buffer allocations are functioning correctly without real-time visibility into congestion signals at every hop. In a 20,000-GPU training fabric, a misconfigured ECN threshold on a single spine port can silently degrade throughput for hundreds of collective operations before the impact surfaces as reduced GPU utilization or increased job completion time. Per-queue congestion counters at sub-5-second granularity enable rapid detection of threshold mistuning, emerging PFC storms, and silent packet loss, allowing operators to intervene before congestion cascades across the fabric.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Export interval | Configurable from 1 second to 30 seconds; default interval SHALL NOT exceed 5 seconds |
| Required counters per queue | PFC frames transmitted, PFC frames received, ECN-marked packets, tail-drop packets, peak queue depth per reporting interval |
| Counter scope | Per-port, per-queue on all leaf and spine switch ports with lossless traffic classes enabled |
| Counter resolution | 64-bit unsigned integers; counters SHALL NOT wrap more frequently than once per 24 hours at sustained line rate |
| Peak queue depth unit | Reported in bytes with a minimum resolution of 1 KB |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates streaming export of all five required per-queue congestion counters for all lossless-priority ports at a 1-second interval, with counters verified against a controlled traffic load that generates PFC pauses, ECN marks, and tail drops. Peak queue depth values correlate with observed buffer utilization during microburst testing.
2. **Partial Compliance:** Vendor exports some but not all five required counters, or exports them only at per-port (not per-queue) granularity, or supports a minimum interval greater than 1 second but not exceeding 5 seconds.
3. **Non-Compliance:** Vendor cannot export per-queue congestion counters via streaming telemetry, or counters are available only through manual CLI polling or device-local logs.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-CG-002

## References

- IETF RFC 3168 — The Addition of Explicit Congestion Notification (ECN) to IP
- IEEE 802.1Qbb — Priority-based Flow Control
- OpenConfig gNMI Specification
- IETF RFC 9232 — Network Telemetry Framework
- `research/topics/lossless-ethernet.md`
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-03-18*
*Last Updated: 2026-03-18*
*Status: Draft*
