# Requirement: REQ-TRN-QOS-004

## Title

Minimum Bandwidth Reservation for RDMA Collective Traffic Class

## Requirement Statement

The network infrastructure **SHALL** reserve a minimum of 70% of available switch port bandwidth for the RDMA collective traffic class using deficit weighted round-robin (DWRR) or equivalent weighted scheduling, with storage I/O traffic receiving at least 15% and management/frontend traffic receiving no more than 10%, applied uniformly across all backend ToR, leaf, and spine switch ports.

## Rationale

Distributed training all-reduce collective operations must sustain near-line-rate RDMA throughput continuously across thousands of GPU compute nodes throughout each training step. Without explicit minimum bandwidth reservations, checkpoint I/O bursts or management traffic spikes can temporarily crowd out gradient synchronization flows, extending job completion time proportionally to the bandwidth deficit experienced during the all-reduce phase. Enforcing minimum reservations through hardware scheduling guarantees that collective operation throughput is preserved regardless of competing traffic volume on shared switch ports.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA collective minimum bandwidth reservation | ≥ 70% of available switch port bandwidth |
| Storage I/O minimum bandwidth reservation | ≥ 15% of available switch port bandwidth |
| Management/frontend maximum bandwidth allocation | ≤ 10% of available switch port bandwidth |
| Scheduling discipline | Deficit weighted round-robin (DWRR) or equivalent weighted scheduling |
| Scope of enforcement | 100% of ToR, leaf, and spine switch ports in the backend network |

## Compliance Criteria

1. **Full Compliance:** Vendor documents the DWRR (or equivalent) queue weights that achieve the required per-class minimums and demonstrates via lab test under full traffic load that RDMA collective throughput is sustained at ≥ 70% of port bandwidth even when storage and management queues are saturated.
2. **Partial Compliance:** Vendor implements weighted scheduling but cannot demonstrate ≥ 70% RDMA reservation under competing load, or applies the policy inconsistently across switch tiers (e.g., leaf switches only).
3. **Non-Compliance:** Vendor does not implement per-class bandwidth reservations, uses strict round-robin scheduling with no weights, or cannot demonstrate that RDMA collective traffic receives guaranteed minimum bandwidth under competing traffic conditions.

## Dependencies

- REQ-TRN-QOS-001 (defines the traffic classes and DSCP assignments that the scheduling weights apply to)
- REQ-TRN-QOS-005 (storage traffic isolation ensures the 15% storage reservation does not contend with the RDMA lossless queue)

## References

- IEEE 802.1Qaz (Enhanced Transmission Selection — DWRR and bandwidth allocation)
- IEEE 802.1Q (Traffic class to queue mapping)
- IETF RFC 2597 (Assured Forwarding PHB — per-class bandwidth guarantees)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
