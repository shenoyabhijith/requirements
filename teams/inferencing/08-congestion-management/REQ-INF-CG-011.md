# Requirement: REQ-INF-CG-011

## Title

Congestion-Related Latency and Drop Root-Cause Telemetry

## Requirement Statement

The infrastructure **SHALL** provide telemetry sufficient to identify congestion-related causes of latency spikes, dropped requests, or service degradation, with per-port per-queue congestion counters exported at intervals of 5 seconds or less.

## Rationale

When inference latency spikes or requests are dropped, operators must quickly determine whether the cause is network congestion, compute overload, or application error. Network telemetry must provide enough granularity — per-port, per-queue, per-traffic-class — to either confirm or eliminate network congestion as the root cause. Without this visibility, troubleshooting devolves into guesswork, and intermittent congestion issues persist undiagnosed.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Counter granularity | Per-port, per-queue on 100% of leaf and spine switches |
| Required counters | Queue depth (current and peak), ECN-marked packets, PFC pause frames (Tx/Rx), tail drops, and retransmissions |
| Export interval | 5 seconds or less |
| Latency measurement | Per-port forwarding latency (ingress-to-egress) where supported by hardware |
| Historical retention | Minimum 24 hours of congestion counter history |

## Compliance Criteria

1. **Full Compliance:** Per-port, per-queue congestion counters (depth, ECN, PFC, drops, retransmissions) exported at 5-second intervals on 100% of switches; per-port latency measurement where hardware supports it; 24-hour retention.
2. **Partial Compliance:** Counters are available but only per-port (not per-queue), or export interval exceeds 5 seconds, or retention is less than 24 hours.
3. **Non-Compliance:** No per-port congestion telemetry is available, or counters are only accessible via manual CLI queries.

## Dependencies

- REQ-INF-CG-001

## References

- RFC 9232 — Network Telemetry Framework
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
