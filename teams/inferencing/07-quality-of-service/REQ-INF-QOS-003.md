# Requirement: REQ-INF-QOS-003

## Title

Differentiated Handling for Premium, Standard, and Background Service Classes

## Requirement Statement

The QoS policy **SHALL** support differentiated handling for premium, standard, internal, and background service classes where required, with each class receiving a distinct scheduling priority and bandwidth allocation.

## Rationale

Not all inference clients have the same SLA. A premium customer paying for guaranteed low-latency inference needs priority over an internal batch evaluation job. Without tiered service classes, all clients receive the same treatment regardless of business priority, making it impossible to offer differentiated SLAs. The QoS design must support at least three tiers of service with distinct scheduling and bandwidth treatment.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Service tiers | Minimum 3: premium (strict latency), standard (best-effort with guarantees), background (lowest priority) |
| Scheduling differentiation | Premium receives strict-priority or highest DWRR weight; background receives lowest weight |
| Bandwidth allocation | Premium guaranteed minimum 40% of shared link bandwidth; background capped at 20% maximum |
| Tier identification | Each tier mapped to a distinct DSCP value or traffic class |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** At least 3 service tiers with distinct scheduling priority and bandwidth allocation; premium guaranteed 40%+ bandwidth; background capped at 20%; each tier has a distinct DSCP marking.
2. **Partial Compliance:** Fewer than 3 tiers, or bandwidth guarantees are not enforced, or tiers share a DSCP value.
3. **Non-Compliance:** No service tier differentiation exists, or all clients receive identical treatment.

## Dependencies

- REQ-INF-QOS-001
- REQ-INF-QOS-002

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
