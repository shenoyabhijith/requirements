# Requirement: REQ-TRN-STOR-003

## Title

Separate PFC Priority for Storage Traffic from RDMA Collective Traffic

## Requirement Statement

The network infrastructure **SHALL** assign storage traffic to a distinct DSCP class and a distinct PFC priority from RDMA collective traffic, and all-reduce bandwidth degradation during sustained checkpoint writes at the aggregate rate specified in REQ-TRN-STOR-001 **SHALL NOT** exceed 5% relative to a no-checkpoint baseline.

## Rationale

Sharing a single lossless PFC priority between RDMA collective traffic and storage traffic is the most commonly repeated mistake in AI storage networking, and it produces head-of-line blocking during checkpoint incast that can collapse all-reduce bandwidth for every concurrent training job. Separating the priorities is the only mechanism that prevents checkpoint windows from driving up job-completion time. A 5% degradation ceiling on all-reduce throughput is tight enough that checkpoint scheduling does not have to be coordinated with collective operations, which is what makes asynchronous checkpoints viable in practice.

## Category

- **Domain:** Storage Networking
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| DSCP separation | Distinct DSCP classes for storage and RDMA collective traffic |
| PFC priority separation | Distinct PFC priorities; no shared lossless priority between the two |
| Maximum all-reduce degradation | 5% or less relative to a no-checkpoint baseline |
| Test condition | Sustained checkpoint writes at the aggregate rate from REQ-TRN-STOR-001 concurrent with all-reduce |
| Scope | 100% of switch ports carrying both classes |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via lab test, distinct DSCP classes and distinct PFC priorities for storage and RDMA collective traffic, with measured all-reduce degradation of 5% or less during sustained checkpoint writes.
2. **Partial Compliance:** Vendor provides distinct DSCP classes but shares a PFC priority, or all-reduce degradation is between 5% and 15% under the test condition.
3. **Non-Compliance:** Storage and RDMA collective traffic share both DSCP and PFC priority, or all-reduce degradation exceeds 15% during checkpoint writes.

## Dependencies

- REQ-TRN-STOR-001

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- RFC 2474 (Differentiated Services Field)
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
