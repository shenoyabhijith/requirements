# Requirement: REQ-TRN-QOS-005

## Title

Dedicated Traffic Class Isolation for Checkpoint Storage I/O

## Requirement Statement

The network infrastructure **SHALL** assign checkpoint and dataset-loading storage traffic, marked DSCP 16 (CS2), to a dedicated hardware queue separate from the RDMA collective traffic class on all Top-of-rack (ToR) and leaf switches in the backend network, ensuring storage I/O bursts do not cause head-of-line blocking on the lossless RDMA priority queue, with storage traffic receiving no more than 25% of available switch port bandwidth under steady-state operation.

## Rationale

Training jobs write large model checkpoints every 30–60 minutes, generating high-bandwidth sequential I/O bursts that compete directly with active RDMA all-reduce collective traffic on shared switch ports. If checkpoint storage and RDMA collective traffic share a PFC-enabled hardware queue, a storage burst triggers PFC pause frames on gradient synchronization flows, stalling collective operations and reducing GPU utilization across all participating GPU compute nodes for the duration of the checkpoint window. Isolating storage traffic to its own queue eliminates this interference and ensures all-reduce throughput is unaffected during checkpoint windows.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Storage traffic DSCP value | DSCP 16 (CS2) — distinct from RDMA collective DSCP 26 (AF31) |
| Queue isolation | Storage I/O mapped to a dedicated hardware queue; must not share a queue with RDMA collective traffic |
| Scope of enforcement | 100% of ToR and leaf switches in the backend network |
| Storage queue scheduling | Lossy (no PFC); storage traffic does not participate in the lossless RDMA priority |
| Checkpoint I/O burst tolerance | Storage queue must sustain checkpoint write bursts without triggering PFC on the RDMA collective queue |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates via switch configuration and lab test that storage traffic (DSCP 16) is mapped to a hardware queue distinct from the RDMA collective queue (DSCP 26) on all ToR and leaf switches, and that a sustained checkpoint write burst at full storage port rate does not generate PFC pause frames on the RDMA collective priority.
2. **Partial Compliance:** Vendor isolates storage and RDMA traffic into separate queues on leaf switches but not ToR switches, or uses DSCP remarking that collapses storage into the RDMA queue under load, leaving residual risk of head-of-line blocking during checkpoint windows.
3. **Non-Compliance:** Vendor maps storage and RDMA collective traffic to the same hardware queue, or the storage queue shares a PFC-enabled priority with RDMA collective traffic.

## Dependencies

- REQ-TRN-QOS-001 (defines the DSCP 26 assignment for RDMA collective traffic and DSCP 16 for storage I/O as part of the traffic classification policy)

## References

- IEEE 802.1Qbb (Priority-based Flow Control — PFC scope and per-priority pause behavior)
- IEEE 802.1Qaz (Enhanced Transmission Selection — queue scheduling and bandwidth allocation)
- IETF RFC 2474 (Differentiated Services Field — DSCP codepoints)
- IETF RFC 2597 (Assured Forwarding PHB Group — CS2 and AF31 codepoints)
- `research/topics/qos-traffic-classification.md`
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
