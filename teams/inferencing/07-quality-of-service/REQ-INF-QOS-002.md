# Requirement: REQ-INF-QOS-002

## Title

Traffic Distinguishability Between Inference Service Types

## Requirement Statement

Real-time or interactive inference traffic **SHALL** be distinguishable from batch inference, replication, telemetry, storage, and administrative traffic through unique DSCP markings applied at the source.

## Rationale

If the network cannot distinguish real-time inference requests from batch scoring jobs or storage transfers, it cannot apply differentiated treatment. Classification must happen at the source — the inference serving framework or host NIC — so that every hop in the path can identify the traffic type and apply the correct queue, scheduling, and buffer treatment. Relying on port-based or destination-based classification is fragile and fails when traffic patterns change.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Classification point | DSCP marking applied at source (inference serving framework or host NIC) |
| Distinguishable traffic types | Real-time inference, batch inference, model replication, telemetry, storage, administrative — minimum 6 types |
| Marking consistency | Same DSCP value for a given traffic type across 100% of hosts |
| Classification method | Application-level marking or NIC-level classification based on destination port, protocol, or flow label |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** At least 6 traffic types are distinguishable via unique DSCP markings applied at the source; markings are consistent across 100% of hosts; classification is documented.
2. **Partial Compliance:** Traffic types are distinguishable but markings are applied at the switch rather than the source, or fewer than 6 types are classified.
3. **Non-Compliance:** No traffic classification exists, or real-time and batch inference traffic are indistinguishable.

## Dependencies

- REQ-INF-QOS-001

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
