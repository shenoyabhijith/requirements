# Requirement: REQ-TRN-CG-001

## Title

ECN Marking Threshold Configurability

## Requirement Statement

The network infrastructure **SHALL** support per-queue Explicit Congestion Notification (ECN) marking with independently configurable minimum threshold (KMIN, range 50 KB to 500 KB) and maximum threshold (KMAX, range 200 KB to 2 MB) at a granularity of 1 KB or finer on all leaf and spine switch ports carrying lossless traffic.

## Rationale

Distributed training collective operations generate synchronized traffic bursts that require precise ECN threshold tuning to balance early congestion signaling against unnecessary rate reduction. Thresholds set too low trigger premature sender throttling, wasting GPU compute cycles during all-reduce and all-gather phases. Thresholds set too high allow queue buildup to exceed buffer capacity, causing packet loss that stalls the entire collective operation across thousands of GPU compute nodes and degrades job completion time.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| KMIN configurable range | 50 KB to 500 KB, minimum adjustment granularity of 1 KB |
| KMAX configurable range | 200 KB to 2 MB, minimum adjustment granularity of 1 KB |
| Configuration scope | Per-queue on every leaf and spine switch port carrying lossless traffic |
| ECN marking behavior | Probabilistic marking between KMIN and KMAX; 100% marking at or above KMAX per RFC 3168 |
| Threshold application | Changes SHALL take effect without disrupting active traffic flows |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates per-queue ECN threshold configuration with KMIN and KMAX independently adjustable in 1 KB increments across the specified ranges, applied to all leaf and spine ports, with probabilistic marking behavior between thresholds confirmed via traffic testing.
2. **Partial Compliance:** Vendor supports ECN threshold configuration but with coarser granularity (greater than 1 KB), a narrower configurable range, or only per-port (not per-queue) granularity.
3. **Non-Compliance:** Vendor does not support configurable ECN marking thresholds, or ECN marking is limited to fixed, non-adjustable values.

## Dependencies

- REQ-TRN-RDMA-001

## References

- IETF RFC 3168 — The Addition of Explicit Congestion Notification (ECN) to IP
- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 8257 — Data Center TCP (DCTCP): TCP Congestion Control for Data Centers
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-03-13*
*Last Updated: 2026-03-13*
*Status: Draft*
