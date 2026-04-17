# Requirement: REQ-TRN-MON-023

## Title

Training Degradation Detection Latency

## Requirement Statement

The monitoring system **SHALL** detect conditions that could degrade synchronized multi-node and multi-GPU training jobs within 60 seconds of onset, including link failures, congestion threshold breaches, PFC storms, environmental exceedances, and power anomalies.

## Rationale

Distributed training relies on tightly synchronized collective operations across thousands of GPUs. When infrastructure conditions degrade, even briefly, straggler nodes delay the entire job. Detecting degradation within 60 seconds limits the blast radius and allows automated or operator-driven remediation before job completion time is materially impacted.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum detection latency | 60 seconds from condition onset to alert generation |
| Detectable conditions | Link failure, congestion threshold breach, PFC storm, ECN saturation, thermal exceedance, power anomaly, cooling failure |
| Alert delivery | Automated notification to operations team and event management system |
| False positive rate | Shall not exceed 1% of total alerts per 24-hour period |
| Inference detection latency | 30 seconds for partial failures affecting user-facing services |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates detection of all specified degradation conditions within 60 seconds of onset with automated alert delivery and a false positive rate at or below 1%.
2. **Partial Compliance:** Vendor detects most conditions within 60 seconds but some condition types exceed the detection window, or false positive rate exceeds 1%.
3. **Non-Compliance:** Vendor cannot detect degradation conditions within 60 seconds, or detection relies on manual observation or polling cycles longer than 60 seconds.

## Dependencies

- REQ-TRN-MON-022
- REQ-TRN-MON-029

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
