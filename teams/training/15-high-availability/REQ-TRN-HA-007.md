# Requirement: REQ-TRN-HA-007

## Title

Minimized Packet Loss and Reordering During Failover

## Requirement Statement

Route convergence and failover mechanisms **SHALL** be engineered to minimize packet loss, reordering, and excessive latency variation during recovery events, with total traffic disruption not exceeding 200 milliseconds for any single failure event.

## Rationale

RDMA transport (RoCEv2) is highly sensitive to packet loss and reordering. During a failover event, if reconvergence takes too long or causes widespread reordering, RDMA connections time out and must be re-established, which can take seconds and stall all GPUs participating in the affected collective operation. Bounding the total disruption window to 200 milliseconds — encompassing BFD detection (150 ms) plus PIC failover (50 ms) — ensures that RDMA transport survives the event without connection teardown.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum total disruption | 200 milliseconds from failure event to full forwarding restoration |
| Failure detection | BFD with 50 ms intervals and multiplier of 3 (150 ms detection) |
| Forwarding update | BGP PIC local failover within 50 milliseconds of detection |
| Packet reordering | Out-of-order packets during failover SHALL NOT exceed 0.1% of total packets on affected flows |
| Latency variation | P99 latency on affected flows SHALL return to within 2x of pre-failure baseline within 500 milliseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates total disruption of 200 milliseconds or less for single failure events; BFD detection at 150 ms or less; PIC failover at 50 ms or less; packet reordering below 0.1%; P99 latency returns to within 2x baseline within 500 milliseconds.
2. **Partial Compliance:** Total disruption is between 200 and 500 milliseconds, or reordering exceeds 0.1% but remains below 1%, or latency recovery takes longer than 500 milliseconds.
3. **Non-Compliance:** Total disruption exceeds 500 milliseconds, or failover causes sustained packet loss or routing instability.

## Dependencies

- REQ-TRN-RT-003
- REQ-TRN-RT-007

## References

- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- IETF RFC 5881 — BFD for IPv4 and IPv6 (Single Hop)
- IETF draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- `research/topics/high-availability-convergence.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
