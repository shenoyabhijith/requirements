# Requirement: REQ-TRN-QOS-006

## Title

Protection of Critical Traffic from Lower-Priority Interference

## Requirement Statement

Lower-priority bulk traffic **SHALL NOT** be permitted to impair the performance of critical collective or synchronization traffic, with RDMA throughput degradation not exceeding 5% when lower-priority traffic is present at 100% of its allocated bandwidth.

## Rationale

Without strict traffic isolation, a burst of lower-priority traffic — such as a large backup job or a storage checkpoint — can consume shared buffer space, trigger PFC pauses on the RDMA queue, or starve RDMA flows of scheduling cycles. The QoS design must guarantee that lower-priority traffic cannot degrade critical collective operations regardless of the lower-priority traffic volume, up to the bandwidth allocation defined in the scheduling policy.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA throughput protection | Degradation not exceeding 5% when lower-priority traffic is at 100% allocated bandwidth |
| Buffer isolation | RDMA queue buffer pool SHALL NOT be shared with best-effort or bulk traffic queues |
| Scheduling protection | RDMA queue receives minimum guaranteed bandwidth via DWRR weight or strict-priority backstop |
| PFC scope | PFC enabled only on RDMA traffic class; lower-priority traffic uses tail-drop, not PFC |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** RDMA throughput degrades by no more than 5% when lower-priority traffic is at full allocated bandwidth; buffer pools are isolated between RDMA and best-effort; PFC is enabled only on RDMA class; scheduling provides guaranteed minimum bandwidth for RDMA.
2. **Partial Compliance:** RDMA throughput degradation exceeds 5% but remains below 10%, or buffer isolation is partial.
3. **Non-Compliance:** Lower-priority traffic causes RDMA throughput degradation exceeding 10%, or buffer pools are fully shared between RDMA and best-effort traffic.

## Dependencies

- REQ-TRN-QOS-004
- REQ-TRN-QOS-005

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
