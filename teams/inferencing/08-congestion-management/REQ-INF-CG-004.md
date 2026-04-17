# Requirement: REQ-INF-CG-004

## Title

Congestion Controls for Shared Infrastructure with Mixed Service Classes

## Requirement Statement

Where inference services share infrastructure with other service classes, the network **SHALL** apply congestion controls that preserve inference performance objectives, with inference P99 latency not exceeding design targets regardless of non-inference traffic volume up to the designed capacity.

## Rationale

Inference clusters often share leaf switches, spine links, or gateway devices with storage, management, and other service traffic. Without congestion controls, a storage checkpoint burst or a management polling storm can fill queues and delay inference packets. Congestion controls — including per-class scheduling, buffer isolation, and rate limiting — must ensure that non-inference traffic cannot degrade inference performance regardless of how much non-inference traffic is present within the designed capacity.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Inference latency protection | P99 latency within design targets regardless of non-inference traffic volume |
| Per-class scheduling | Inference and non-inference traffic in separate scheduling classes with guaranteed bandwidth |
| Buffer isolation | Inference queue buffer not shared with non-inference traffic classes |
| Rate limiting | Non-inference classes rate-limited to their allocated share; excess traffic tail-dropped |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Inference P99 latency meets design targets with non-inference traffic at 100% of allocated capacity; per-class scheduling and buffer isolation are deployed; non-inference traffic is rate-limited.
2. **Partial Compliance:** Inference latency meets targets at moderate non-inference load but degrades at high non-inference load, or buffer isolation is partial.
3. **Non-Compliance:** Non-inference traffic causes inference latency to exceed design targets, or no per-class congestion controls exist.

## Dependencies

- REQ-INF-CG-001
- REQ-INF-CG-003

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/qos-traffic-classification.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
