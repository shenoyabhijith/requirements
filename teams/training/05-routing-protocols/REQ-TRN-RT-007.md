# Requirement: REQ-TRN-RT-007

## Title

Hardware-Offloaded Bidirectional Forwarding Detection

## Requirement Statement

All leaf and spine switches in the training fabric **SHALL** support hardware-offloaded Bidirectional Forwarding Detection (BFD) with a minimum transmit and receive interval of 50 milliseconds and a detection multiplier of 3.

## Rationale

BFD is the primary failure detection mechanism that triggers fast convergence in the eBGP underlay. When BFD runs in software on the switch control-plane CPU, heavy BGP processing or telemetry collection can delay BFD packet transmission, causing false-positive session teardowns. False positives trigger unnecessary PFC storms, RDMA connection resets, and fabric-wide reconvergence that disrupts training jobs across thousands of GPUs. Hardware offload isolates BFD timing from control-plane load, ensuring detection reliability under all operating conditions.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| BFD minimum transmit interval | 50 milliseconds |
| BFD minimum receive interval | 50 milliseconds |
| Detection multiplier | 3 (detection time of 150 milliseconds) |
| Offload requirement | BFD packet generation and reception processed in hardware or dedicated microcontroller, not on the main control-plane CPU |
| Session scale | Sufficient BFD sessions to cover all BGP peerings on each switch at full fabric scale |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates hardware-offloaded BFD on all leaf and spine switches at 50 ms intervals with a multiplier of 3, with BFD session scale sufficient for all BGP peerings at the required fabric scale. BFD timing remains stable under heavy control-plane load.
2. **Partial Compliance:** Vendor supports BFD at the required intervals but offloads only on some switch models, or achieves hardware offload with a minimum interval greater than 50 ms but not exceeding 100 ms.
3. **Non-Compliance:** Vendor relies on software-based BFD processing on the control-plane CPU, or cannot support the required detection intervals.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-003

## References

- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- IETF RFC 5881 — Bidirectional Forwarding Detection for IPv4 and IPv6 (Single Hop)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
