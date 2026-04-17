# Requirement: REQ-INF-QOS-004

## Title

Latency Protection for Inference Flows Against Lower-Priority Congestion

## Requirement Statement

QoS controls **SHALL** protect latency-sensitive inference flows from congestion caused by lower-priority traffic, with real-time inference P99 latency not exceeding design targets regardless of lower-priority traffic volume up to designed capacity.

## Rationale

Lower-priority traffic — batch inference, storage I/O, telemetry export, model replication — shares the fabric with real-time inference requests. Without QoS controls, a burst of model replication traffic can fill queues on shared links, adding milliseconds of queuing delay to latency-sensitive inference responses. QoS must guarantee that lower-priority traffic cannot degrade real-time inference latency regardless of how much lower-priority traffic is present within the designed capacity.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Latency protection | Real-time inference P99 latency within design targets with lower-priority traffic at 100% allocated bandwidth |
| Buffer isolation | Real-time inference queue buffer not shared with lower-priority classes |
| Scheduling protection | Real-time inference receives priority scheduling or guaranteed minimum bandwidth |
| PFC scope | PFC (if used) enabled only on RDMA class; inference frontend traffic uses ECN or tail-drop, not PFC |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Real-time inference P99 latency meets design targets with lower-priority traffic at 100% allocation; buffer isolation is implemented; priority scheduling provides bandwidth guarantee; PFC scope is limited to RDMA.
2. **Partial Compliance:** Latency protection exists but P99 degrades slightly (within 20%) when lower-priority traffic is at capacity, or buffer isolation is partial.
3. **Non-Compliance:** Lower-priority traffic causes inference latency to exceed design targets, or no QoS-based latency protection exists.

## Dependencies

- REQ-INF-QOS-001
- REQ-INF-QOS-003

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
