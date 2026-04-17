# Requirement: REQ-TRN-CG-017

## Title

Transient Burst vs. Sustained Congestion Differentiation

## Requirement Statement

Operators **SHALL** be able to distinguish transient burst behavior from sustained pathological congestion using congestion telemetry with a minimum time resolution of 1 second.

## Rationale

Not all congestion is equal. Transient microbursts lasting microseconds to milliseconds are normal in AI fabrics and are absorbed by buffers without requiring operator intervention. Sustained congestion lasting seconds to minutes indicates a structural problem — a misconfigured flow, a failed link causing traffic concentration, or an oversubscribed path. If the monitoring system cannot distinguish between these two conditions, operators either ignore all congestion alerts (missing real problems) or respond to every burst (wasting time on non-issues). The system must provide time-series data at sufficient resolution to differentiate the two.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum time resolution | 1-second sampling for congestion counters |
| Burst classification | Events lasting less than 100 milliseconds classified as transient |
| Sustained classification | Events lasting more than 5 seconds classified as sustained and triggering escalated alerting |
| Historical analysis | Minimum 24 hours of congestion counter history retained for trend analysis |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Congestion telemetry provides 1-second resolution; transient and sustained congestion are distinguishable based on duration thresholds; sustained events trigger escalated alerting; 24 hours of counter history is retained.
2. **Partial Compliance:** Telemetry resolution exceeds 1 second but is 5 seconds or less, or transient/sustained classification is not automated.
3. **Non-Compliance:** Congestion telemetry does not support time-series analysis, or resolution is coarser than 5 seconds, or there is no mechanism to distinguish transient from sustained congestion.

## Dependencies

- REQ-TRN-CG-007
- REQ-TRN-CG-016

## References

- RFC 9232 — Network Telemetry Framework
- `research/topics/streaming-telemetry.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
