# Requirement: REQ-TRN-MON-031

## Title

Per-Port Per-Queue Congestion Visibility for Training Traffic

## Requirement Statement

Network telemetry for training **SHALL** be capable of identifying persistent or intermittent congestion that would impair collective communication performance, with per-port and per-queue visibility into queue depth, ECN-marked packet count, PFC pause frame count, and tail-drop discard count on all leaf and spine switches.

## Rationale

Collective operations such as all-reduce and all-to-all generate synchronized traffic bursts that can cause localized congestion on specific ports and queues. Without per-port per-queue granularity, operators cannot distinguish between healthy queue utilization and congestion that degrades training throughput. Identifying both persistent and intermittent congestion is essential because even brief PFC storms or queue overflows can stall collective operations and reduce GPU utilization.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Visibility granularity | Per-port and per-queue on all leaf and spine switch interfaces |
| Required counters | Queue depth, ECN-marked packets, PFC pause frames, tail-drop discards |
| Congestion detection | Ability to distinguish persistent congestion (lasting more than 10 seconds) from intermittent bursts (sub-second to 10 seconds) |
| Collection interval | 5 seconds or less for all congestion counters |
| Microburst detection | Hardware-level histogram or event-driven export for sub-second congestion events |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates per-port per-queue visibility for all required counters on all leaf and spine switches, with 5-second or faster collection intervals and microburst detection capability.
2. **Partial Compliance:** Vendor provides per-port but not per-queue granularity, or some required counters are unavailable, or microburst detection is not supported.
3. **Non-Compliance:** Vendor provides only aggregate switch-level or interface-level counters without per-queue breakdowns, or collection intervals exceed 10 seconds.

## Dependencies

- REQ-TRN-MON-022
- REQ-TRN-MON-023

## References

- OpenConfig qos YANG model
- OpenConfig gNMI Specification
- RFC 3168 (ECN)
- IEEE 802.1Qbb (PFC)
- `research/topics/streaming-telemetry.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
