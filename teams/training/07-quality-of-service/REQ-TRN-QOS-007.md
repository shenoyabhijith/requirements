# Requirement: REQ-TRN-QOS-007

## Title

Queue Scheduling and Buffer Engineering for High-Throughput Training

## Requirement Statement

Queue scheduling, shaping, and buffer assignment **SHALL** be engineered to support high-throughput distributed training operations at 400 Gbps or greater per GPU NIC port.

## Rationale

Distributed training generates sustained, high-bandwidth flows that are sensitive to scheduling delays and buffer exhaustion. Queue scheduling must provide sufficient throughput to RDMA queues without starving other classes, shaping must prevent any single class from monopolizing link capacity, and buffer assignment must absorb bursts without unnecessary PFC activation. These mechanisms must be tuned for 400 Gbps per-port line rates where microsecond-level queuing delays translate to measurable throughput loss across thousands of concurrent flows.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Port line rate | 400 Gbps or greater per GPU NIC port |
| RDMA queue bandwidth guarantee | Minimum 80% of port bandwidth via DWRR weight or equivalent |
| Scheduling latency | Queue scheduling decisions completed in hardware at line rate with no software intervention |
| Buffer assignment | Per-queue buffer allocation documented per device role; dynamic allocation preferred with guaranteed minimums per queue |
| Shaping (optional) | MAY apply per-class rate shaping to prevent non-RDMA classes from exceeding their allocated share |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Queue scheduling operates at 400 Gbps line rate in hardware; RDMA queue receives at least 80% bandwidth guarantee; buffer assignment is documented per device role with guaranteed minimums; scheduling supports high-throughput training without software bottlenecks.
2. **Partial Compliance:** Scheduling operates at line rate but RDMA bandwidth guarantee is below 80%, or buffer assignment lacks guaranteed minimums.
3. **Non-Compliance:** Queue scheduling requires software intervention, or no bandwidth guarantees are provided for any traffic class.

## Dependencies

- REQ-TRN-QOS-004
- REQ-TRN-QOS-005

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
