# Requirement: REQ-TRN-EXT-002

## Title

Telemetry Export for External Interfaces

## Requirement Statement

The network infrastructure **SHALL** export real-time telemetry for all external-facing ports at intervals of 5 seconds or less, covering queue occupancy, ECN mark rate, packet discard count, and interface utilization.

## Rationale

Training workloads require rapid detection of congestion and packet loss on external interfaces, since a saturated external link can stall dataset ingestion and reduce GPU utilization across an entire job. Streaming telemetry at 5-second intervals enables operators to detect and respond to bandwidth exhaustion or packet loss events before they affect job completion time. Without continuous visibility, congestion events on external interfaces may go undetected until they manifest as job slowdowns or missed training deadlines.

## Category

- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Telemetry export interval | ≤ 5 seconds |
| Port coverage | 100% of external-facing interfaces |
| Required metrics | Queue occupancy, ECN mark rate, packet discard count, interface utilization |
| Export protocol | Streaming telemetry (gNMI/gRPC or equivalent) |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates streaming export of all four required metrics for all external-facing ports at intervals of 5 seconds or less, with evidence from a running system or lab test.
2. **Partial Compliance:** Vendor exports only a subset of required metrics, covers only some external-facing ports, or exports at intervals greater than 5 seconds.
3. **Non-Compliance:** Vendor cannot provide the required metrics, or relies only on manual polling or device-local logs without streaming export capability.

## Dependencies

- None

## References

- OpenConfig telemetry models (openconfig.net)
- IETF RFC 8641 (Subscription to YANG Notifications for Datastore Updates)
- `research/topics/qos-traffic-classification.md`

---

*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
