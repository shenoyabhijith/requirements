# Requirement: REQ-INF-RT-004

## Title

Traffic Engineering for North-South Inference Traffic Patterns

## Requirement Statement

The routing architecture **SHALL** support traffic engineering for north-south inference traffic, distributing inbound client requests across multiple entry points with no single gateway or border device carrying more than 40% of aggregate inference ingress traffic.

## Rationale

Inference traffic is predominantly north-south — clients send requests inbound and receive responses outbound. Unlike training's east-west collective patterns, inference ingress concentrates at gateway and border devices. If all client traffic enters through a single gateway, that device becomes a bottleneck and single point of failure. Traffic engineering via BGP anycast, DNS-based distribution, or ECMP across border devices ensures that ingress load is spread and no single entry point is overwhelmed.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum per-gateway load | No single gateway or border device carries more than 40% of aggregate inference ingress |
| Distribution mechanism | BGP anycast, DNS-based load distribution, or ECMP across border routers |
| Path diversity | Minimum 3 independent ingress paths for inference traffic |
| Failure redistribution | Failure of one ingress path redistributes traffic to survivors within 5 seconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No gateway carries more than 40% of ingress; at least 3 independent ingress paths exist; failure redistribution within 5 seconds; distribution mechanism is documented.
2. **Partial Compliance:** Multiple ingress paths exist but one gateway carries 40-60% of traffic, or redistribution exceeds 5 seconds.
3. **Non-Compliance:** All inference ingress through a single gateway, or no traffic engineering for north-south traffic.

## Dependencies

- REQ-INF-RT-003

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- RFC 4786 — Operation of Anycast Services
- `research/topics/external-connectivity-dci.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
