# Requirement: REQ-TRN-CG-004

## Title

Hardware Microburst Detection via Configurable Queue Depth Histograms

## Requirement Statement

The network infrastructure **SHALL** provide hardware-based queue depth histogram telemetry with a minimum time resolution of 1 microsecond on all backend ToR, leaf, and spine switch ports, with configurable queue depth thresholds that trigger event-driven export to the network management system when queue occupancy exceeds operator-defined levels.

## Rationale

Training all-reduce collective operations generate synchronized incast microbursts that fill switch buffers in microseconds — far below the 1–5 second sampling intervals of standard streaming telemetry — triggering PFC pause frames before ECN-based rate control can respond. Without hardware histogram visibility at microsecond resolution, operators cannot distinguish normal all-reduce burst patterns from pathological congestion that will degrade job completion time, making root-cause analysis of GPU utilization drops and unexpected PFC activations impossible. Hardware histograms with event-driven export enable operators to correlate microburst events with PFC trigger frequency, ECN marking rate, and GPU performance metrics to identify and resolve congestion hotspots before they impact training jobs.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Histogram time resolution | ≤ 1 microsecond |
| Queue depth threshold configurability | Operator-configurable per port and per queue |
| Export trigger | Event-driven export when queue depth exceeds configured threshold |
| Scope of enforcement | 100% of ToR, leaf, and spine backend switch ports |
| Histogram bucket granularity | Configurable; minimum of 8 buckets per queue per port |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test that hardware queue depth histograms are available at ≤ 1 microsecond resolution on all backend switch ports, that threshold-triggered event-driven export fires within 10 milliseconds of a queue depth exceedance, and that histogram data is accessible via a standards-based management interface (e.g., OpenConfig or gNMI).
2. **Partial Compliance:** Vendor provides hardware histogram telemetry but at coarser than 1 microsecond resolution, or histograms are available only on a subset of switch ports (e.g., leaf but not ToR or spine), or export is periodic rather than event-driven.
3. **Non-Compliance:** Vendor does not provide hardware-based queue depth histograms, relies solely on periodic software polling for queue depth visibility, or cannot export histogram data to an external management system.

## Dependencies

- REQ-TRN-CG-001 (ECN thresholds — histogram data is used to validate that ECN Kmin and Kmax are tuned correctly relative to observed burst depths)
- REQ-TRN-CG-002 (PFC watchdog — histogram data is used to correlate microburst events with PFC watchdog activations)

## References

- OpenConfig gNMI Specification (streaming telemetry and event-driven subscriptions)
- RFC 8641 (Subscriptions to YANG Notifications — event-driven telemetry export)
- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
