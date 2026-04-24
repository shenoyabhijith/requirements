# Requirement: REQ-INF-EXT-007
## Title
Quality of Service Classification for Inferencing Traffic
## Requirement Statement
The external network **SHALL** implement DSCP-based QoS classification on all external-facing interfaces to differentiate latency-sensitive inference token streaming traffic (EF PHB, DSCP 46) from bulk model weight transfer and best-effort management traffic, guaranteeing token streaming flows receive no less than 70% of available link capacity under congestion.
## Rationale
Inferencing clusters simultaneously carry latency-sensitive interactive token streams and bulk traffic including model weight distribution to new inference nodes and telemetry export. Without traffic classification, bulk transfers can induce queuing on the same interfaces carrying interactive sessions, causing millisecond-scale jitter that violates TTFT and TTLT SLAs. Explicit per-hop behavior enforcement ensures interactive flows are protected during traffic bursts.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Token streaming traffic marking | DSCP EF (46) — Expedited Forwarding PHB |
| Bulk transfer traffic marking | DSCP AF11 (10) — Assured Forwarding |
| Management traffic marking | DSCP CS0 (0) — Best Effort |
| Enforcement scope | All external-facing interfaces on inference path |
| Minimum token streaming bandwidth guarantee | ≥ 70% of link capacity under full congestion |
## Compliance Criteria
1. **Full Compliance:** DSCP EF marking enforced end-to-end, token streaming traffic receives ≥ 70% of link capacity under full congestion, verified by concurrent traffic injection test.
2. **Partial Compliance:** DSCP marking present but bandwidth guarantee below 70%, or enforcement absent on one or more external interfaces.
3. **Non-Compliance:** No QoS classification implemented on external-facing inference interfaces.
## Dependencies
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
- REQ-INF-EXT-003 (Inferencing Response Egress Throughput Capacity)
## References
- IETF RFC 2474 (Definition of the Differentiated Services Field)
- IETF RFC 3246 (An Expedited Forwarding PHB)
- IETF RFC 2597 (Assured Forwarding PHB Group)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---

