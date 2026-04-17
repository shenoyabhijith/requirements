# Requirement: REQ-TRN-QOS-004

## Title

Explicit Queue and Forwarding Behavior Mapping

## Requirement Statement

Training traffic classes **SHALL** map to explicit queues and forwarding behaviors defined by the network design, with a minimum of 4 hardware queues per port dedicated to classified traffic.

## Rationale

Without explicit queue mapping, traffic classes compete in shared queues where scheduling behavior is unpredictable. RDMA traffic requires a lossless queue with PFC enabled; CNP traffic requires a high-priority strict-priority queue; storage and management traffic require separate queues to prevent cross-class interference. Explicit mapping ensures that each traffic class receives its intended forwarding treatment — loss behavior, scheduling priority, and buffer allocation — regardless of what other traffic is present on the port.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum hardware queues | 4 per port dedicated to classified traffic (RDMA, CNP, storage, management) |
| Queue-to-class mapping | Each classified traffic type assigned to a dedicated queue; no two lossless classes sharing a queue |
| Forwarding behavior per queue | Documented: scheduling discipline (SP or DWRR), weight, PFC state, ECN state, buffer allocation |
| Default queue | Unclassified traffic directed to a best-effort queue separate from all classified queues |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Each port provides at least 4 hardware queues for classified traffic; each traffic class maps to a dedicated queue; forwarding behavior (scheduling, PFC, ECN, buffer) is documented per queue; unclassified traffic uses a separate best-effort queue.
2. **Partial Compliance:** Queues are assigned but fewer than 4, or two classified traffic types share a queue, or forwarding behavior is not fully documented.
3. **Non-Compliance:** Traffic classes are not mapped to explicit queues, or all traffic shares a single queue.

## Dependencies

- REQ-TRN-QOS-001
- REQ-TRN-QOS-002

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
