# Requirement: REQ-INF-MON-005

## Title

Fault Isolation to Smallest Practical Service Domain

## Requirement Statement

The monitoring design **SHALL** support fault isolation to the smallest practical service domain, enabling operators to localize failures to an individual leaf switch, a single rack, or a specific link within 60 seconds of alarm generation, with fault-domain boundaries explicitly defined in the monitoring topology model.

## Rationale

In a 20,000-GPU inference environment, a fault affecting a single rack or leaf switch may impact only a small subset of inference services. Without granular fault isolation, operators waste time investigating unrelated infrastructure, extending mean time to resolution. Defining explicit fault-domain boundaries in the monitoring model accelerates root-cause identification and limits unnecessary service disruption.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum fault isolation granularity | Individual leaf switch, single rack, or specific link |
| Fault localization time | 60 seconds or less from alarm generation |
| Topology model requirement | Explicit fault-domain boundaries for every service block |
| Alarm context | Each alarm shall include fault-domain identifier, affected device, and impacted service scope |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates fault isolation to individual leaf, rack, or link level within 60 seconds, with a topology model that defines fault-domain boundaries and alarm context that includes domain identifier and service scope.
2. **Partial Compliance:** Vendor can isolate faults to a pod or service block but not to individual leaf or rack level, or fault localization exceeds 60 seconds.
3. **Non-Compliance:** Vendor provides only device-level alarms with no topology-aware fault-domain context, or cannot localize faults below the pod or fabric level.

## Dependencies

- REQ-TRN-MON-001
- REQ-TRN-MON-003

## References

- RFC 9232 (Network Telemetry Framework)
- OpenConfig openconfig-network-instance YANG model
- `research/topics/streaming-telemetry.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
