# Requirement: REQ-INF-CG-007

## Title

Burst Absorption Without Loss or Tail-Latency Growth

## Requirement Statement

The network **SHALL** manage short-duration traffic bursts of up to 200% of steady-state rate for a minimum of 5 seconds without packet loss or P99 tail-latency growth exceeding 3x the unloaded baseline.

## Rationale

Inference traffic is inherently bursty — client request patterns follow diurnal cycles, model-loading operations create transient spikes, and fan-out queries generate incast bursts at aggregation points. The network must absorb these bursts through sufficient buffering and queue management without dropping packets or allowing tail latency to spike beyond acceptable bounds. If bursts cause packet loss, TCP retransmissions add hundreds of milliseconds to response times; if they cause excessive queuing, tail latency degrades client experience.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Burst magnitude | Up to 200% of steady-state rate |
| Burst duration | Minimum 5 seconds |
| Packet loss during burst | Zero for lossless classes; less than 0.01% for lossy classes |
| P99 latency during burst | Not exceeding 3x unloaded baseline |
| Buffer sizing | Sufficient to absorb burst without triggering packet drops on inference traffic class |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Network absorbs 200% bursts for 5 seconds with zero loss on lossless classes, less than 0.01% loss on lossy classes, and P99 latency within 3x baseline.
2. **Partial Compliance:** Bursts are absorbed but P99 latency exceeds 3x (up to 5x), or lossy class loss exceeds 0.01% (up to 0.1%).
3. **Non-Compliance:** Bursts cause packet loss on lossless classes, or P99 latency exceeds 5x baseline, or the network does not absorb 200% bursts.

## Dependencies

- REQ-INF-CG-001

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/switching-fabric-performance.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
