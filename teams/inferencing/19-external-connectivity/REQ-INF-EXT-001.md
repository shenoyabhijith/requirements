# Requirement: REQ-INF-EXT-001
## Title
Inferencing Endpoint External Network Uplink Redundancy
## Requirement Statement
The external network serving inference endpoints **SHALL** provide fully redundant uplink paths with no single point of failure, supporting automatic failover within 30 ms or less under any single link or node failure condition.
## Rationale
Inferencing clusters serve live production traffic with strict availability SLAs. A single uplink failure without sub-30 ms failover causes active inference requests to time out, degrading user-facing model response latency beyond acceptable bounds. Unlike training workloads where a brief interruption results in pipeline stalls, inference failures are directly customer-visible and may trigger SLA breach events. Automatic failover without operator intervention is required to meet five-nines availability targets.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Maximum failover time | ≤ 30 ms |
| Redundancy model | Active-active or active-standby (no single point of failure) |
| Recovery mechanism | Automatic (no operator intervention required) |
| Test method | Induced link failure under peak inference request load |
## Compliance Criteria
1. **Full Compliance:** Vendor demonstrates automatic failover ≤ 30 ms on all uplink paths with no dropped inference requests exceeding a single TCP retransmission window, verified under peak load.
2. **Partial Compliance:** Failover occurs between 30 ms and 200 ms, or requires partial operator intervention to complete.
3. **Non-Compliance:** No redundant path exists, failover exceeds 200 ms, or manual recovery is required.
## Dependencies
- None
## References
- IETF RFC 5880 (Bidirectional Forwarding Detection)
- IEEE 802.1AX (Link Aggregation Control Protocol)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
