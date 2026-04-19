# Requirement: REQ-INF-CG-001

## Title

Configurable ECN Marking Thresholds for Latency-Sensitive Inference RDMA Traffic

## Requirement Statement

The network infrastructure **SHALL** support per-port, per-queue configurable ECN marking thresholds — minimum queue depth (Kmin) and maximum queue depth (Kmax) — for the RDMA model-parallel inference traffic queue on all backend switches, with Kmin configurable across a range of at least 50 KB to 500 KB and Kmax configurable to at least 1 MB, to enable early congestion signaling before queue depth degrades time-to-first-token latency.

## Rationale

Inference RDMA traffic is latency-sensitive rather than throughput-optimized; a Kmin threshold tuned for training workloads (500 KB or higher) allows queue depth to grow deep enough to add hundreds of microseconds of queuing latency before ECN signals trigger DCQCN rate reduction, directly degrading time-to-first-token (TTFT) for in-flight user requests. A lower configurable Kmin (50 KB–500 KB) enables ECN marking to fire earlier, keeping queues shallow and bounding per-hop queuing latency to maintain TTFT SLAs. Without per-port, per-queue configurability, operators cannot tune ECN thresholds independently for inference RDMA queues without affecting other traffic classes sharing the same switch.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Kmin configurable range | 50 KB to 500 KB minimum range (operator-selectable per port per queue) |
| Kmax configurable minimum | At least 1 MB |
| Threshold relationship constraint | Kmin < Kmax < PFC xOFF threshold (enforced by switch configuration) |
| Scope of configurability | 100% of ToR, leaf, and spine backend switch ports |
| Recommended Kmin for inference | 50 KB–200 KB to keep queues shallow and bound per-hop queuing latency |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via configuration interface and lab test that Kmin and Kmax are independently configurable per port and per queue within the specified ranges on all backend switch tiers, and that ECN marking fires at the configured Kmin threshold under synthetic inference RDMA incast traffic, measured with hardware timestamping or external test equipment.
2. **Partial Compliance:** Vendor supports configurable ECN thresholds but applies them globally rather than per-port and per-queue, or the configurable range does not reach as low as 50 KB for Kmin, leaving operators unable to tune thresholds for latency-sensitive inference traffic without affecting other queues.
3. **Non-Compliance:** Vendor provides only fixed or non-configurable ECN marking thresholds, does not support ECN marking on the RDMA model-parallel inference queue, or cannot demonstrate that threshold configuration takes effect at line rate on all backend switch tiers.

## Dependencies

- None

## References

- IETF RFC 3168 (Explicit Congestion Notification — ECN marking behavior and CE bit signaling)
- IEEE 802.1Qbb (Priority-based Flow Control — relationship between ECN Kmax and PFC xOFF threshold)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments," ACM SIGCOMM 2015
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
