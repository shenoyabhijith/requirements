# Requirement: REQ-TRN-CG-018

## Title

Proactive Congestion Remediation Based on Trends

## Requirement Statement

The system **SHOULD** support proactive remediation based on congestion trends, with automated alerting when congestion indicators exceed defined thresholds for more than 60 consecutive seconds before training jobs are materially impacted.

## Rationale

Reactive congestion management — waiting until a training job fails or degrades significantly before intervening — wastes GPU compute time and may require costly job restarts. Proactive remediation uses trending congestion indicators (rising queue depths, increasing ECN mark rates, growing PFC pause counts) to detect emerging congestion before it reaches the threshold that degrades collective operations. Alerting operators or triggering automated mitigation during this early window allows intervention before training job performance is materially affected.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Trend detection window | Congestion indicators monitored over rolling 60-second windows |
| Alert threshold examples | Queue depth sustained above 70% of buffer for 60 seconds; ECN mark rate exceeding 5% for 60 seconds; PFC pause rate exceeding 100 frames/second for 60 seconds |
| Alert delivery | Alerts delivered to operations team within 10 seconds of threshold breach |
| Automated remediation (optional) | MAY support automated actions such as traffic rerouting, rate adjustment, or drain of affected paths |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** System monitors congestion indicators over rolling windows and generates alerts within 10 seconds when thresholds are exceeded for 60 consecutive seconds; alert thresholds are configurable; operators receive actionable alerts before training job degradation.
2. **Partial Compliance:** Trend-based alerting is available but thresholds are not configurable, or alert delivery exceeds 10 seconds.
3. **Non-Compliance:** No trend-based congestion alerting is available, or congestion is only detected after training job performance has degraded.

## Dependencies

- REQ-TRN-CG-007
- REQ-TRN-CG-016
- REQ-TRN-CG-017

## References

- RFC 9232 — Network Telemetry Framework
- `research/topics/streaming-telemetry.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
