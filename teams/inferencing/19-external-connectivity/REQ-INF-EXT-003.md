# Requirement: REQ-INF-EXT-003
## Title
Inferencing Response Egress Throughput Capacity
## Requirement Statement
The external network **SHALL** support sustained egress throughput of at least 1.2 Tbps to deliver inference response payloads and token streams to clients without introducing egress-side queuing delays exceeding 1 ms under peak load.
## Rationale
Inferencing response payloads, particularly for large language model token streaming, are asymmetric — egress volume is substantially larger than ingress request size. A cluster generating tokens across tens of thousands of concurrent sessions produces continuous high-volume egress traffic. Egress queuing delay directly adds to time-to-last-token (TTLT) latency and is indistinguishable to clients from model inference latency, making network egress a hidden SLA risk without an explicit throughput floor.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum sustained egress throughput | ≥ 1.2 Tbps |
| Maximum egress queuing delay | ≤ 1 ms under peak load |
| Concurrency model | Simultaneous ingress + egress at stated rates |
| Test duration | Minimum 10 minutes at combined full rate |
## Compliance Criteria
1. **Full Compliance:** Vendor demonstrates ≥ 1.2 Tbps sustained egress with ≤ 1 ms queuing delay over a 10-minute concurrent ingress + egress test window.
2. **Partial Compliance:** Egress throughput between 600 Gbps and 1.2 Tbps, or queuing delay between 1 ms and 5 ms under peak load.
3. **Non-Compliance:** Egress below 600 Gbps, or egress queuing delay exceeds 5 ms under peak concurrent load.
## Dependencies
- REQ-INF-EXT-002 (Inferencing Traffic Ingress Throughput Capacity)
## References
- OCP Open Rack Standards (data center fabric external connectivity)
- IETF RFC 6349 (Framework for TCP Throughput Testing)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
