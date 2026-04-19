# Requirement: REQ-TRN-EXT-004

## Title

High-Throughput Dataset Ingestion Bandwidth

## Requirement Statement

The external network **SHALL** support continuous dataset ingestion at a sustained rate of 3 Tbps or greater with a packet loss rate not exceeding 0.01% under steady-state ingestion load.

## Rationale

A 20,000-GPU training cluster requires large dataset movement at scale; training-heavy workloads typically demand 0.5–2 Tbps of mixed ingress/egress, and a cluster of this size pushes well beyond that range during peak dataset loading phases. Packet loss above 0.01% on the ingestion path introduces TCP retransmissions that reduce effective throughput and extend the dataset loading window, leaving GPUs idle before training steps can begin. Without a defined ingestion bandwidth floor and loss target, the external interface may become the limiting factor for GPU utilization during data pipeline stages.

## Category

- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum sustained ingestion bandwidth | ≥ 3 Tbps |
| Maximum packet loss rate | ≤ 0.01% under steady-state ingestion load |
| Congestion management | ECN-enabled on all external-facing interfaces |
| Test duration | Minimum 10 minutes at full target rate |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates sustained ≥ 3 Tbps ingestion throughput with measured packet loss ≤ 0.01% over a 10-minute test window, with ECN enabled on all external-facing interfaces.
2. **Partial Compliance:** Vendor demonstrates throughput below 3 Tbps but above 1 Tbps, or packet loss between 0.01% and 0.1%, or ECN is not enabled on all external interfaces.
3. **Non-Compliance:** Vendor cannot sustain 1 Tbps or more of ingestion throughput, or packet loss exceeds 0.1% under the stated test conditions.

## Dependencies

- None

## References

- IETF RFC 3168 (Explicit Congestion Notification)
- OCP Open Rack Standards (data center fabric external connectivity)
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*
