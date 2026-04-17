# Requirement: REQ-TRN-MON-028

## Title

Time-Aligned Correlation of Infrastructure and Training Metrics

## Requirement Statement

The telemetry platform **SHALL** support correlation between infrastructure events and training job performance impact using time-aligned metrics with a maximum clock drift of 1 second across all telemetry sources.

## Rationale

Determining whether a network congestion event, power fluctuation, or cooling anomaly caused a training performance drop requires precise time alignment. When telemetry sources drift beyond 1 second, correlating cause and effect becomes unreliable, especially for collective operations that complete in milliseconds. Tight time synchronization across all data sources is essential for accurate root-cause analysis.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum clock drift | 1 second across all telemetry sources |
| Time synchronization protocol | NTP or PTP for all monitored devices and telemetry collectors |
| Correlation capability | Infrastructure events linkable to training job performance metrics by timestamp |
| Supported data sources | Network switches, power distribution, cooling systems, GPU compute nodes, job schedulers |
| Timestamp format | UTC with sub-second precision (millisecond or better) |
| Inference correlation | Infrastructure events correlated with inference application latency and error rates |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates time-aligned correlation across network, power, cooling, and compute telemetry sources with verified clock drift of 1 second or less and UTC timestamps at millisecond precision or better.
2. **Partial Compliance:** Vendor supports time alignment for some telemetry sources but clock drift exceeds 1 second for certain infrastructure domains, or timestamps lack sub-second precision.
3. **Non-Compliance:** Vendor cannot correlate infrastructure events with training job performance, or telemetry sources operate on unsynchronized clocks.

## Dependencies

- REQ-TRN-MON-027
- REQ-TRN-MON-022

## References

- IEEE 1588 (Precision Time Protocol)
- RFC 5905 (NTPv4)
- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
