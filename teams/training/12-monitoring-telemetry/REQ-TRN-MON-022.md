# Requirement: REQ-TRN-MON-022

## Title

Training Telemetry Metric Scope and Export Interval

## Requirement Statement

The telemetry platform **SHALL** export network utilization, congestion indicators (ECN marks, PFC pause frames, per-queue depth), latency indicators, power loading, rack thermal conditions, and cooling delivery status at intervals of 5 seconds or less for all training infrastructure components.

## Rationale

Training workloads generate sustained, bursty collective communication patterns that can cause congestion within seconds. Exporting telemetry at 5-second intervals or less ensures operators and automated systems detect congestion events, thermal anomalies, and power imbalances before they degrade GPU utilization or stall training jobs. Longer intervals risk missing transient events that accumulate into significant performance loss.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum export interval | 5 seconds or less |
| Network metrics | Interface utilization, ECN-marked packet count, PFC pause frame count, per-queue depth, packet discard count |
| Latency metrics | Switch hop latency histograms or percentile measurements |
| Power metrics | Per-rack and per-PDU power loading in kW |
| Thermal metrics | Inlet and outlet air temperature per rack, coolant supply and return temperature |
| Cooling metrics | Cooling unit delivery status, fan speed, and capacity utilization percentage |
| Inference export interval | 10 seconds for inference infrastructure telemetry |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates streaming export of all specified metric categories at intervals of 5 seconds or less across 100% of training infrastructure components.
2. **Partial Compliance:** Vendor exports some but not all specified metric categories at the required interval, or some components export at intervals greater than 5 seconds.
3. **Non-Compliance:** Vendor cannot export the required metrics at 5-second intervals, or relies on polling-based collection exceeding 5-second intervals.

## Dependencies

- REQ-TRN-MON-021
- REQ-TRN-MON-031

## References

- OpenConfig gNMI Specification
- RFC 9232 (Network Telemetry Framework)
- RFC 8641 (Subscription to YANG Notifications)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
