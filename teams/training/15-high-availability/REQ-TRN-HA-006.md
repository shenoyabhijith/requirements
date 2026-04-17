# Requirement: REQ-TRN-HA-006

## Title

Uninterrupted Forwarding for Surviving Flows After Single Failure

## Requirement Statement

The infrastructure **SHALL** support uninterrupted forwarding for surviving flows after a single component failure, with zero packet loss and no more than 0.1% packet reordering on flows that do not traverse the failed component.

## Rationale

When a link or switch fails, only flows that were using the failed path should be affected. Flows on unrelated paths must continue without interruption. In RDMA-based training workloads, even brief packet loss on unaffected flows causes retransmissions that stall collective operations across many GPUs. Ensuring that the failure recovery process — including routing reconvergence, ECMP rehashing, and PFC behavior — does not disturb flows on healthy paths is essential to protecting active training jobs that have no dependency on the failed component.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Surviving flow continuity | Zero packet loss on flows not traversing the failed component |
| ECMP rehashing scope | Only flows mapped to the failed path are reassigned; all other flow-to-path mappings preserved (resilient hashing) |
| PFC containment | PFC pauses triggered by the failure SHALL NOT propagate to ports carrying surviving flows |
| Convergence side effects | No microloops, transient blackholes, or routing oscillations affecting surviving flows during reconvergence |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates zero packet loss on surviving flows during a single component failure; resilient ECMP hashing preserves unaffected flow mappings; PFC pauses do not propagate to unaffected ports; no microloops or transient blackholes are observed on surviving paths.
2. **Partial Compliance:** Surviving flows experience brief disruption (less than 50 milliseconds) during reconvergence, or PFC containment is not fully verified.
3. **Non-Compliance:** Surviving flows experience sustained packet loss, or ECMP rehashing disrupts all flows regardless of whether they traverse the failed component.

## Dependencies

- REQ-TRN-HA-004
- REQ-TRN-LB-017

## References

- RFC 2992 — Analysis of an Equal-Cost Multi-Path Algorithm
- IEEE 802.1Qbb — Priority-based Flow Control (PFC)
- IETF draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- `research/topics/high-availability-convergence.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
