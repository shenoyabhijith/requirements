# Requirement: REQ-INF-EXT-004
## Title
Time-to-First-Token Network Latency Contribution
## Requirement Statement
The external network **SHALL** contribute no more than 2 ms of one-way latency to the time-to-first-token (TTFT) path, measured from the client request arriving at the cluster edge to the first response byte departing the cluster edge, at the 99th percentile under peak load.
## Rationale
Time-to-first-token is the primary latency metric governing perceived inference responsiveness for interactive applications. Network latency on the inference path directly adds to TTFT and cannot be hidden by model optimizations. A 2 ms one-way network latency budget preserves the majority of the TTFT budget for GPU compute and KV-cache operations. Exceeding this bound degrades user experience for latency-sensitive applications including real-time chat, code completion, and voice interfaces.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum one-way network latency (TTFT path) | ≤ 2 ms at P99 |
| Measurement point | Cluster edge ingress to cluster edge egress |
| Measurement condition | Under peak concurrent inference request load |
| Percentile target | 99th percentile across 10-minute measurement window |
## Compliance Criteria
1. **Full Compliance:** P99 one-way network latency on the TTFT path ≤ 2 ms under peak load, measured at cluster edge ingress and egress points.
2. **Partial Compliance:** P99 latency between 2 ms and 8 ms under peak load, or measurement methodology does not meet specified conditions.
3. **Non-Compliance:** P99 latency exceeds 8 ms under peak load, or vendor cannot demonstrate edge-to-edge latency measurement.
## Dependencies
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
- REQ-INF-EXT-003 (Inferencing Response Egress Throughput Capacity)
## References
- IETF RFC 6349 (Framework for TCP Throughput Testing)
- IETF RFC 3168 (Explicit Congestion Notification)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
