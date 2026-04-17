# Requirement: REQ-TRN-QOS-008

## Title

Starvation Prevention for Lower-Priority Operational Traffic

## Requirement Statement

The QoS design **SHOULD** minimize starvation risk for lower-priority but operationally necessary traffic, ensuring that management and telemetry traffic receives a minimum of 1% of port bandwidth under all conditions.

## Rationale

Management, telemetry, and orchestration traffic is lower priority than RDMA but operationally essential — if management traffic is completely starved during congestion, operators lose visibility and control of the fabric precisely when they need it most. Similarly, telemetry starvation creates monitoring blind spots during congestion events. A minimum bandwidth guarantee for these classes ensures that operational traffic remains functional even when RDMA and storage traffic consume the majority of available bandwidth.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum management bandwidth | 1% of port bandwidth guaranteed under all conditions |
| Minimum telemetry bandwidth | 1% of port bandwidth guaranteed under all conditions |
| Starvation detection | Alert generated if any classified queue receives zero scheduling cycles for more than 1 second |
| DWRR minimum weight | Non-zero DWRR weight assigned to all operational traffic queues |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Management and telemetry queues each receive a minimum of 1% port bandwidth under all conditions; DWRR weights are non-zero for all operational queues; starvation (zero scheduling for >1 second) triggers an alert.
2. **Partial Compliance:** Minimum bandwidth guarantees are implemented but below 1%, or starvation detection is not available.
3. **Non-Compliance:** Lower-priority operational traffic has no minimum bandwidth guarantee, or management/telemetry traffic is completely starved during high RDMA utilization.

## Dependencies

- REQ-TRN-QOS-004
- REQ-TRN-QOS-007

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
