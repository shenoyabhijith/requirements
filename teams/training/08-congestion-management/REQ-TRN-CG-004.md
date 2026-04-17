# Requirement: REQ-TRN-CG-004

## Title

Minimization of Microburst Loss, Head-of-Line Blocking, and Flow Starvation

## Requirement Statement

The network **SHALL** minimize sustained congestion, microburst-induced packet loss, head-of-line blocking, and unfair flow starvation, with no single flow receiving less than 50% of its fair-share bandwidth under steady-state congested conditions.

## Rationale

Each of these congestion pathologies degrades training performance differently: microburst loss triggers RDMA retransmissions that stall collectives; head-of-line blocking from PFC pauses spreads congestion to uninvolved flows; flow starvation causes asymmetric throughput across GPU ranks, forcing all GPUs to wait for the slowest. The congestion management system must address all four pathologies simultaneously — fixing one while ignoring others simply shifts the performance impact rather than eliminating it.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Microburst absorption | Switch buffers SHALL absorb microbursts of at least 100 microseconds duration at line rate without packet loss |
| HOL blocking prevention | PFC pauses on one traffic class SHALL NOT affect forwarding on other classes; PFC containment within one hop of congestion source |
| Flow starvation threshold | No single flow SHALL receive less than 50% of its fair-share bandwidth under steady-state congestion |
| Sustained congestion mitigation | ECN-based congestion control SHALL reduce sending rate before queue depth triggers PFC pauses |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates microburst absorption at 100 microseconds at line rate without loss; PFC HOL blocking contained to one hop and one traffic class; no flow receives less than 50% fair-share under congestion; ECN-based rate reduction prevents PFC activation under normal congestion.
2. **Partial Compliance:** Vendor addresses some but not all four pathologies, or flow starvation exceeds the 50% fair-share threshold, or microburst absorption capacity is below 100 microseconds.
3. **Non-Compliance:** Vendor does not address microburst loss, HOL blocking, or flow starvation, or congestion management relies solely on tail-drop.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-CG-002

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/lossless-ethernet.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
