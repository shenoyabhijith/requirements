# Requirement: REQ-TRN-RDMA-005

## Title

Misconfiguration Blast-Radius Detection

## Requirement Statement

The test plan **SHALL** verify that misconfiguration of one node, rail, or switch does not silently degrade the broader cluster without detection by the monitoring and alerting system.

## Rationale

In a 20,000-GPU fabric, a single misconfigured node — such as one with an incorrect MTU, wrong DSCP marking, or disabled congestion control — can generate traffic that triggers PFC pauses, causes packet drops, or creates asymmetric routing behavior that degrades performance for hundreds of neighboring nodes. If the monitoring system does not detect and alert on this degradation, the issue persists silently, reducing GPU utilization and extending job completion time without any operator visibility. Blast-radius testing confirms that the observability stack catches configuration-induced degradation before it spreads.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Misconfiguration scenarios | MTU mismatch on one node, DSCP marking error on one node, PFC disabled on one switch port, and ECN disabled on one switch port |
| Detection requirement | Monitoring system generates an alert within 60 seconds of the misconfiguration being introduced |
| Blast-radius measurement | Throughput and latency measured on nodes sharing the same rail or pod as the misconfigured device to quantify impact scope |
| Containment verification | Performance degradation caused by the misconfiguration SHALL NOT affect more than one rail (or equivalent failure domain) |
| Remediation verification | Correcting the misconfiguration restores performance to within 5% of baseline within 30 seconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor introduces each specified misconfiguration scenario; the monitoring system generates an alert within 60 seconds for each; blast-radius measurement confirms degradation is contained to one rail or failure domain; correcting the misconfiguration restores performance to within 5% of baseline within 30 seconds.
2. **Partial Compliance:** Vendor tests misconfiguration scenarios but the monitoring system detects fewer than all scenarios within 60 seconds, or degradation extends beyond one rail, or recovery time exceeds 30 seconds.
3. **Non-Compliance:** Vendor does not test misconfiguration blast-radius scenarios, or misconfigurations cause silent cluster-wide degradation without detection.

## Dependencies

- REQ-TRN-RDMA-002
- REQ-TRN-RDMA-003

## References

- `research/topics/streaming-telemetry.md`
- `research/topics/lossless-ethernet.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
