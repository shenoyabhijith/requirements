# Requirement: REQ-INF-STOR-002

## Title

Storage Traffic Class Isolation from RDMA Model-Parallel Inference Traffic

## Requirement Statement

The network infrastructure **SHALL** carry storage traffic in a distinct DSCP traffic class and distinct hardware queue from RDMA model-parallel inference traffic on every switch port that carries both classes, and head-of-line delay imposed on the RDMA class by sustained storage reads at 100 Gb/s per source node **SHALL NOT** exceed 10 microseconds above the unloaded baseline forwarding latency.

## Rationale

On switch ports shared between model artifact distribution traffic and RDMA model-parallel inference traffic, storage read bursts during model rollout can fill shared queues and inject head-of-line blocking on the RDMA class, causing time-to-first-token spikes that coincide exactly with rollout events. Putting the two classes in separate hardware queues is the only mechanism that holds the interference bound predictable under sustained storage load, and the 10 microsecond ceiling matches the isolation target used elsewhere in the inference fabric specification for comparable workload interactions. Without this isolation, safe model rollout windows have to be negotiated against user-facing inference latency instead of being independent operations.

## Category

- **Domain:** Storage Networking
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation mechanism | Distinct DSCP class and distinct hardware queue for storage vs RDMA model-parallel |
| Maximum head-of-line delay on RDMA class | 10 microseconds or less above unloaded baseline |
| Test condition | Sustained storage read at 100 Gb/s per source node on shared port |
| Scope | 100% of switch ports that carry both storage and RDMA model-parallel traffic |
| DSCP preservation | Markings preserved end-to-end across the backend inference fabric |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via lab test with hardware timestamping or external test equipment, that sustained 100 Gb/s storage reads on a shared port increase RDMA head-of-line delay by 10 microseconds or less above baseline, with both classes assigned to distinct hardware queues.
2. **Partial Compliance:** Vendor provides distinct DSCP classes but shares a single hardware queue, or head-of-line delay exceeds 10 microseconds under the test condition, or isolation is enforced on only a subset of shared ports.
3. **Non-Compliance:** Storage and RDMA model-parallel traffic share both DSCP class and hardware queue on any shared port.

## Dependencies

- None

## References

- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IEEE 802.1Qbb (Priority-based Flow Control)
- RFC 2474 (Differentiated Services Field)
- `research/topics/qos-traffic-classification.md`
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
