# Requirement: REQ-TRN-QOS-003

## Title

Strict-Priority Queue Assignment for Congestion Notification Packets

## Requirement Statement

The network infrastructure **SHALL** assign all Congestion Notification Packet (CNP) traffic, marked DSCP 48 (CS6), to a strict-priority hardware queue on every backend switch, ensuring CNP packets are forwarded ahead of all lower-priority traffic regardless of RDMA data queue depth, with CNP traffic consuming no more than 1% of available port bandwidth under steady-state operation.

## Rationale

CNP packets carry the congestion signal that drives DCQCN sender rate reduction during RDMA all-reduce collective operations. If CNP traffic shares a weighted queue with the RDMA data it is signaling against, congestion causes CNP delivery to be delayed at precisely the moment it is most needed, allowing senders to continue transmitting at full rate until PFC pause frames intervene. During large-scale training all-reduce incast events, this delayed signaling forces the fabric to rely on PFC rather than proactive rate control, increasing the risk of pause frame propagation and reducing effective GPU utilization across the entire training job.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| CNP DSCP value | DSCP 48 (CS6) |
| CNP queue type | Strict priority (not weighted round-robin or deficit weighted round-robin) |
| Scope of enforcement | 100% of ToR, leaf, and spine switches in the backend network |
| CNP bandwidth ceiling | No explicit bandwidth cap; strict priority serves CNP before all other queues |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via switch configuration and lab test that CNP traffic (DSCP 48) is mapped to a strict-priority queue on all backend ToR, leaf, and spine switches, and that CNP packets are forwarded ahead of queued RDMA data traffic under congestion conditions.
2. **Partial Compliance:** Vendor maps CNP to strict priority on some but not all switch tiers (e.g., leaf switches only), or uses a high-weight DWRR queue rather than true strict priority, leaving residual risk of CNP delay under heavy load.
3. **Non-Compliance:** Vendor does not differentiate CNP from other RDMA traffic in the hardware queue configuration, or CNP shares a weighted queue with RDMA data traffic.

## Dependencies

- REQ-TRN-QOS-001 (defines the DSCP 48 assignment for CNP as part of the traffic classification policy)

## References

- IEEE 802.1Qaz (Enhanced Transmission Selection — strict priority and weighted scheduling)
- IETF RFC 3168 (Explicit Congestion Notification)
- IETF RFC 2474 (Differentiated Services Field — DSCP codepoints)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments," ACM SIGCOMM 2015
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
