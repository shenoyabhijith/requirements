# Requirement: REQ-INF-CG-010

## Title

Differentiated Treatment for Real-Time and Background Inference

## Requirement Statement

The system **SHOULD** support differentiated treatment between user-facing real-time inference and lower-priority background inference operations, with real-time inference receiving scheduling priority and guaranteed minimum bandwidth of 70% of the inference traffic class allocation.

## Rationale

Not all inference traffic is equally latency-sensitive. Real-time interactive inference serving user-facing APIs requires consistent sub-second latency, while batch inference jobs, model evaluation runs, and offline scoring tolerate higher latency. Treating both identically wastes the opportunity to protect real-time traffic during congestion. Differentiated treatment ensures that background inference operations do not compete with real-time requests for scheduling priority or buffer space.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Real-time inference bandwidth guarantee | Minimum 70% of inference traffic class allocation |
| Scheduling priority | Real-time inference scheduled ahead of background inference |
| Classification method | DSCP differentiation between real-time (higher priority) and background (lower priority) inference |
| Background inference treatment | Rate-limited or shaped to prevent interference with real-time traffic |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Real-time inference receives 70% minimum bandwidth guarantee and scheduling priority; DSCP differentiates real-time from background; background inference is rate-limited; real-time latency is unaffected by background load.
2. **Partial Compliance:** Differentiation exists but bandwidth guarantee is below 70%, or background traffic is not rate-limited.
3. **Non-Compliance:** No differentiation between real-time and background inference, or both share a single queue without priority.

## Dependencies

- REQ-INF-CG-003

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- IETF RFC 2474 — Definition of the Differentiated Services Field
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
