# Requirement: REQ-INF-MON-003

## Title

Rapid Detection of Partial Failures in Inference Clusters

## Requirement Statement

The monitoring system **SHALL** detect partial failures that degrade user-facing inference services without causing complete outages, with detection occurring within 30 seconds of fault onset, covering link degradation, single-path loss, optic power deviation beyond 2 dBm from baseline, and intermittent packet loss exceeding 0.01%.

## Rationale

Partial failures in inference environments are particularly harmful because they silently degrade latency and throughput without triggering hard-down alarms. A single degraded link can increase tail latency for a subset of inference requests, reducing overall service quality. Rapid detection within 30 seconds limits the blast radius and enables operators to reroute traffic or isolate the fault before end-user impact becomes widespread.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Detection time for partial failures | 30 seconds or less from fault onset |
| Optic power deviation threshold | Greater than 2 dBm from calibrated baseline |
| Packet loss detection threshold | Greater than 0.01% on any monitored interface |
| Link degradation detection | FEC corrected-error rate exceeding pre-FEC BER of 1e-8 |
| Coverage | 100% of data-plane links in inference service blocks |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates automated detection of all specified partial failure types within 30 seconds across 100% of data-plane links, with documented alarm generation and escalation workflow.
2. **Partial Compliance:** Vendor detects partial failures but exceeds the 30-second detection window for one or more failure types, or covers less than 100% of data-plane links.
3. **Non-Compliance:** Vendor cannot detect partial failures automatically, or relies solely on complete link-down events for fault detection.

## Dependencies

- REQ-INF-MON-001
- REQ-INF-MON-007

## References

- IEEE 802.3-2022 (FEC and optic monitoring)
- OpenConfig openconfig-platform YANG model (transceiver diagnostics)
- `research/topics/streaming-telemetry.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
