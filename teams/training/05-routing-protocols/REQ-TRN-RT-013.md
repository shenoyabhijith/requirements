# Requirement: REQ-TRN-RT-013

## Title

NTP or PTP Time Synchronization Across All Network Devices

## Requirement Statement

All network devices, GPU compute nodes, and management systems **SHALL** be synchronized to a common time source using NTP or PTP with maximum clock drift not exceeding 1 millisecond between any two devices in the fabric.

## Rationale

Accurate time synchronization is foundational to multiple network functions: BFD timers depend on consistent clock accuracy for sub-second failure detection; telemetry timestamps must be correlatable across devices for root-cause analysis; log events from different devices must be time-ordered for incident reconstruction; and congestion metrics must align temporally for cross-device correlation. Without consistent time synchronization, a 5-second clock drift between two switches makes it impossible to determine event ordering during a failure, and BFD timers may fire spuriously if the local clock drifts faster than the configured interval.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Synchronization protocol | NTP (RFC 5905) or PTP (IEEE 1588) |
| Maximum clock drift | 1 millisecond between any two devices |
| Time source | Minimum 2 independent NTP/PTP servers for redundancy |
| Coverage | 100% of network devices, GPU compute nodes, and management systems |
| Monitoring | Clock offset monitored and alerted if drift exceeds 1 millisecond |
| Stratum / accuracy | NTP stratum 2 or better; PTP grandmaster with GPS or atomic reference where used |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All devices synchronized via NTP or PTP with drift under 1 millisecond; at least 2 redundant time sources; clock offset monitored and alerted; 100% coverage.
2. **Partial Compliance:** Time synchronization is deployed but drift exceeds 1 millisecond (up to 10 milliseconds), or monitoring is not in place, or coverage is below 100%.
3. **Non-Compliance:** No time synchronization is deployed, or clock drift exceeds 10 milliseconds, or time sources are not redundant.

## Dependencies

- None

## References

- IETF RFC 5905 — Network Time Protocol Version 4
- IEEE 1588 — Precision Time Protocol (PTP)
- `research/topics/streaming-telemetry.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
