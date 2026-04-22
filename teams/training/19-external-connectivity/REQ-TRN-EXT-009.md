# Requirement: REQ-TRN-EXT-009
## Title
Network Telemetry and Per-Flow Monitoring
## Requirement Statement
The external network **SHALL** export per-flow telemetry at a minimum sampling rate of 1:1000 packets using IPFIX or sFlow v5 to a customer-accessible collector endpoint, with a maximum export latency of 60 seconds from event occurrence to collector receipt.
## Rationale
Diagnosing ingestion pipeline degradation requires visibility into flow-level metrics including packet loss, reorder events, and per-source throughput distribution. Without granular telemetry, root-cause analysis of performance anomalies is limited to coarse interface counters, extending mean time to resolution and prolonging GPU idle periods. A 60-second export latency bound ensures that anomalies are visible to automated monitoring systems within a single training step window.
## Category
- **Domain:** External Connectivity
- **Priority:** Medium
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Telemetry protocol | IPFIX (RFC 7011) or sFlow v5 |
| Minimum sampling rate | 1:1000 packets |
| Maximum export latency | ≤ 60 seconds from event to collector receipt |
| Collector model | Customer-managed collector endpoint supported |
| Flow record fields | Source/dest IP, port, DSCP, packet count, byte count, loss indication |
## Compliance Criteria
1. **Full Compliance:** IPFIX or sFlow v5 telemetry exported at ≥ 1:1000 sampling with ≤ 60 s export latency to a customer-managed collector, with all required flow record fields present.
2. **Partial Compliance:** Telemetry available but sampling rate below 1:1000, export latency between 60 s and 300 s, or customer collector access is restricted.
3. **Non-Compliance:** No per-flow telemetry available, or customer-managed collector endpoint is not supported.
## Dependencies
- None
## References
- IETF RFC 7011 (Specification of the IP Flow Information Export Protocol)
- sFlow v5 Specification (sflow.org)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
