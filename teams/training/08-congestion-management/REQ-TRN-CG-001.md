# Requirement: REQ-TRN-CG-001

## Title

Configurable ECN Marking Thresholds for RDMA Collective Traffic

## Requirement Statement

The network infrastructure **SHALL** support per-port, per-queue configurable ECN marking thresholds — minimum queue depth (Kmin) and maximum queue depth (Kmax) — for the RDMA collective traffic queue on all backend ToR, leaf, and spine switches, with Kmin configurable across a range of at least 150 KB to 1 MB and Kmax configurable to at least 2 MB, to enable tuning for the large gradient payloads generated during all-reduce collective operations.

## Rationale

Training all-reduce collective operations generate large, synchronized bursts of RDMA gradient traffic that cause queue depth to spike rapidly; a Kmin threshold set too low triggers ECN marking prematurely during normal burst behavior, causing DCQCN to reduce sender rates unnecessarily and lowering effective collective throughput. Conversely, a Kmin set too high delays congestion signaling until queues are nearly full, forcing the fabric to rely on PFC rather than proactive rate control and increasing the risk of pause storm propagation. Per-port, per-queue configurability allows operators to tune Kmin and Kmax to actual deployment traffic patterns, sustaining maximum collective throughput while preserving lossless behavior throughout the training job.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Kmin configurable range | 150 KB to 1 MB minimum range (operator-selectable per port per queue) |
| Kmax configurable minimum | At least 2 MB |
| Threshold relationship constraint | Kmin < Kmax < PFC xOFF threshold (enforced by switch configuration) |
| Scope of configurability | 100% of ToR, leaf, and spine backend switch ports |
| Recommended Kmin for training | 500 KB–1 MB to accommodate large all-reduce gradient payloads |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via configuration interface and lab test that Kmin and Kmax are independently configurable per port and per queue within the specified ranges on all backend switch tiers, and that ECN marking behavior matches configured thresholds under synthetic all-reduce traffic load.
2. **Partial Compliance:** Vendor supports configurable ECN thresholds but applies them globally rather than per-port and per-queue, or the configurable range does not reach 1 MB for Kmin or 2 MB for Kmax, leaving operators unable to tune for training all-reduce traffic patterns.
3. **Non-Compliance:** Vendor provides only fixed or non-configurable ECN marking thresholds, does not support ECN marking on the RDMA collective traffic queue, or cannot demonstrate that threshold configuration takes effect at line rate on all backend switch tiers.

## Dependencies

- REQ-TRN-QOS-001 (defines the RDMA collective traffic class and dedicated hardware queue to which ECN thresholds apply)
- REQ-TRN-QOS-003 (CNP strict-priority queue — ECN marks on RDMA traffic generate CNP packets that must be forwarded without delay)

## References

- IETF RFC 3168 (Explicit Congestion Notification — ECN marking behavior and CE bit signaling)
- IEEE 802.1Qbb (Priority-based Flow Control — relationship between ECN Kmax and PFC xOFF threshold)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments," ACM SIGCOMM 2015
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
