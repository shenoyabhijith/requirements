# Requirement: REQ-TRN-EXT-005
## Title
External Network End-to-End Latency Bound
## Requirement Statement
The external ingestion path **SHALL** exhibit a round-trip time (RTT) not exceeding 5 ms at the 99th percentile between the cluster edge and the primary dataset storage endpoint under steady-state ingestion load.
## Rationale
TCP congestion control algorithms are sensitive to RTT. Elevated RTT reduces the TCP congestion window size and limits effective throughput, particularly for long-lived high-bandwidth flows. At 3 Tbps ingestion rates, a P99 RTT exceeding 5 ms can substantially reduce effective TCP throughput, undermining the bandwidth requirement defined in REQ-TRN-EXT-004 even when raw link capacity is sufficient.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum P99 RTT | ≤ 5 ms (cluster edge to dataset storage endpoint) |
| Measurement condition | Under steady-state 3 Tbps ingestion load |
| Percentile target | 99th percentile across 10-minute measurement window |
| Probe protocol | ICMP and TCP baseline probes |
## Compliance Criteria
1. **Full Compliance:** P99 RTT ≤ 5 ms measured under full steady-state ingestion load across a 10-minute window.
2. **Partial Compliance:** P99 RTT between 5 ms and 15 ms under load, or measurement methodology deviates from specified probe protocol.
3. **Non-Compliance:** P99 RTT exceeds 15 ms under load, or vendor cannot demonstrate RTT measurement under production conditions.
## Dependencies
- REQ-TRN-EXT-004 
## References
- IETF RFC 6349 (Framework for TCP Throughput Testing)
- IETF RFC 3168 (Explicit Congestion Notification)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
