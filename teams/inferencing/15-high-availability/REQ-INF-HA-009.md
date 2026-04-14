# Requirement: REQ-INF-HA-009

## Title

Alternate Forwarding Paths for Inference Traffic

## Requirement Statement

The network **SHALL** provide alternate forwarding paths for inference traffic in the event of link, transceiver, or switch failure, with traffic rerouted to alternate paths within 200 milliseconds.

## Rationale

Inference traffic traverses the leaf-spine fabric between load balancers and GPU compute nodes. When a link, transceiver, or switch fails, the network must reroute affected traffic to surviving paths fast enough that client-facing latency impact is bounded. The 200 millisecond target — encompassing BFD detection (150 ms) and BGP PIC failover (50 ms) — keeps the disruption window short enough that most inference requests complete without timeout, and load balancers can absorb the brief interruption without dropping requests.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Reroute time | Traffic on alternate path within 200 milliseconds of failure |
| Failure detection | BFD with 50 ms intervals and multiplier of 3 (150 ms detection) |
| Path switchover | BGP PIC failover within 50 milliseconds of detection |
| Alternate path capacity | Surviving paths SHALL have sufficient capacity to absorb rerouted traffic without congestion-induced loss |

## Compliance Criteria

1. **Full Compliance:** Alternate paths are available for all inference traffic; rerouting completes within 200 milliseconds; BFD detects failures at 150 ms or less; PIC failover at 50 ms or less; surviving path capacity is sufficient for rerouted traffic.
2. **Partial Compliance:** Rerouting occurs but takes 200-500 milliseconds, or surviving paths experience transient congestion during rerouting.
3. **Non-Compliance:** No alternate forwarding paths exist, or rerouting exceeds 500 milliseconds.

## Dependencies

- REQ-INF-HA-001

## References

- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- IETF draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- `research/topics/high-availability-convergence.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
