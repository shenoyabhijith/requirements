# Requirement: REQ-TRN-EXT-003

## Title

Border Routing High Availability

## Requirement Statement

The external network **SHALL** maintain redundant border gateways with no single point of failure, achieving external connectivity failover in 1 second or less following any single link or device failure.

## Rationale

Training workloads cannot tolerate external connectivity loss because a complete loss of north-south connectivity interrupts dataset ingestion and blocks distributed checkpointing to remote storage, both of which stall active training jobs. A 1-second failover target limits the duration of any external disruption to an interval that does not cause job-level errors in most training frameworks. Without defined redundancy and failover requirements, a single border gateway failure could cause an extended outage that forces a training job to restart from the last checkpoint.

## Category

- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Border gateway redundancy | Minimum 2 active border gateways; no single device is a single point of failure |
| Failover time | ≤ 1 second following any single link or device failure |
| BGP session redundancy | Dual BGP sessions to each upstream provider from independent border gateways |
| Physical path diversity | Diverse fiber entry paths to each border gateway |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via lab test or documented reference design that external connectivity is restored within 1 second following a simulated single border gateway or uplink failure, with dual BGP sessions and physically diverse fiber paths verified.
2. **Partial Compliance:** Vendor provides redundant border gateways but failover time exceeds 1 second (e.g., 1–5 seconds), or physical path diversity is not fully documented or verified.
3. **Non-Compliance:** Vendor design includes any single point of failure in the external border routing path, or failover time exceeds 5 seconds.

## Dependencies

- None

## References

- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- IETF RFC 4271 (BGP-4)
- IEEE 802.1Qbb (Priority-based Flow Control)

---

*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
