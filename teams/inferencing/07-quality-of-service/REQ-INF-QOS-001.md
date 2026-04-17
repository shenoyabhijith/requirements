# Requirement: REQ-INF-QOS-001

## Title

QoS Class Definition Based on Service Criticality and Latency Sensitivity

## Requirement Statement

The inference environment **SHALL** define a minimum of 5 QoS classes based on service criticality, latency sensitivity, and business priority, with each class documented with its DSCP marking, queue assignment, and performance objective.

## Rationale

Inference environments serve diverse traffic types with fundamentally different requirements — real-time API responses require sub-100-millisecond latency, batch scoring tolerates seconds, and management traffic is best-effort. Without explicit QoS class definitions tied to service criticality, all traffic competes equally for resources, and latency-sensitive requests are degraded by bulk transfers. Defining QoS classes based on business priority ensures that the network delivers service treatment matched to each traffic type's actual requirements.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum QoS classes | 5: real-time inference, batch inference, storage, telemetry/management, best-effort |
| Class definition fields | DSCP value, 802.1p priority, queue assignment, scheduling discipline, bandwidth allocation, loss tolerance, latency target |
| Policy format | Structured document, version-controlled, approved before production deployment |
| Class-to-SLA mapping | Each class linked to a defined service-level objective |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** At least 5 QoS classes are defined with DSCP, queue, scheduling, bandwidth, and latency parameters per class; each class maps to a service-level objective; the policy is version-controlled and approved.
2. **Partial Compliance:** Fewer than 5 classes are defined, or some fields (latency target, loss tolerance) are missing per class.
3. **Non-Compliance:** No QoS classes are defined, or all inference traffic is treated as a single undifferentiated class.

## Dependencies

- None

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
