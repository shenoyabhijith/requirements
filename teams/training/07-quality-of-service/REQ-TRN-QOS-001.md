# Requirement: REQ-TRN-QOS-001

## Title

Traffic Class DSCP Mapping for Backend Network

## Requirement Statement

The network infrastructure **SHALL** classify backend traffic into a minimum of four distinct traffic classes — RDMA/collective operations, Congestion Notification Packets (CNP), storage, and management — and assign each class a unique Differentiated Services Code Point (DSCP) value, with RDMA/collective traffic marked at DSCP 26 (AF31) or higher and CNP traffic marked at DSCP 48 (CS6), configured and preserved consistently across 100% of Top-of-rack (ToR), leaf, and spine switches in the backend fabric.

## Rationale

Distributed training workloads generate concurrent traffic types that have fundamentally different loss and latency tolerances: RDMA collective operations require lossless treatment, CNP signals must reach senders with minimal delay to drive congestion control, storage traffic bursts during checkpoint windows, and management traffic is best-effort. Without an explicit, uniformly applied DSCP-to-class mapping, a single misconfigured switch silently reclassifies traffic mid-path, causing collective operations to share queues with best-effort traffic or CNP signals to arrive late — both outcomes increase tail latency for allreduce operations and extend job completion time. Consistent end-to-end classification is the prerequisite on which all downstream QoS controls (scheduling weights, PFC scope, ECN thresholds) depend.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum number of traffic classes | 4 (RDMA/collective, CNP, storage, management) |
| RDMA/collective operations DSCP | DSCP 26 (AF31) or higher assured-forwarding class |
| CNP DSCP | DSCP 48 (CS6) |
| Storage DSCP | Dedicated value distinct from the RDMA/collective class |
| Management / frontend DSCP | DSCP 0 (Best Effort) |
| Policy scope | 100% of ToR, leaf, and spine switches in the backend fabric |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates a documented DSCP-to-traffic-class mapping covering all four required classes, with configuration evidence (running config or policy snapshots) showing identical mapping applied on every ToR, leaf, and spine switch in the backend fabric. Traffic captures or switch counters confirm correct per-class queue assignment under test load.
2. **Partial Compliance:** Vendor supports four traffic classes but applies the mapping inconsistently (e.g., missing on spine switches), uses overlapping DSCP values for RDMA and storage, or cannot demonstrate end-to-end DSCP preservation through the full switch path.
3. **Non-Compliance:** Vendor supports fewer than four traffic classes, does not support DSCP-based classification, or cannot apply a uniform mapping across the fabric without manual per-switch override.

## Dependencies

- None

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field in IPv4 and IPv6 Headers
- IETF RFC 2597 — Assured Forwarding PHB Group
- IETF RFC 3246 — An Expedited Forwarding PHB
- IEEE 802.1Q — Virtual Bridged Local Area Networks (CoS / PCP marking)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-04*
*Last Updated: 2026-04-04*
*Status: Draft*
