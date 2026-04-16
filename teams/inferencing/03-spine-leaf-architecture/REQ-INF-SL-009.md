# Requirement: REQ-INF-SL-009

## Title

Redundancy for Service Continuity During Individual Component Failures

## Requirement Statement

The inference fabric **SHOULD** provide sufficient redundancy to maintain service during individual switch, optic, or pathway failures without exceeding a 50-millisecond traffic reconvergence window.

## Rationale

Individual component failures—such as a single spine switch, an optic transceiver, or a cable pathway—are expected events in a 20,000 GPU fabric. The fabric must absorb these failures transparently so that inference services remain available. Providing redundant paths and rapid failover protects against service degradation and avoids cascading failures that could impact broader inference capacity.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Single spine switch failure | Service maintained with no more than 50 ms reconvergence |
| Single optic failure | Traffic rerouted via alternate path within 50 ms |
| Single cable pathway failure | Redundant pathway absorbs traffic without manual intervention |
| Minimum spine redundancy | N+1 spine switches per pod |
| Minimum uplink redundancy | At least 2 independent uplinks per leaf switch |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates uninterrupted inference service during simulated single switch, optic, and pathway failures, with reconvergence within 50 milliseconds and documented N+1 spine redundancy.
2. **Partial Compliance:** Vendor maintains service during single failures but reconvergence exceeds 50 milliseconds (up to 200 milliseconds), or provides N+1 redundancy for spine switches only.
3. **Non-Compliance:** Single component failure causes service interruption exceeding 200 milliseconds, or fabric lacks redundant paths for any component type.

## Dependencies

- REQ-INF-SL-007
- REQ-INF-SL-005

## References

- RFC 5880 (Bidirectional Forwarding Detection)
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
