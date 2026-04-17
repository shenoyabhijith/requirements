# Requirement: REQ-INF-CAB-003

## Title

Support for Both East-West Service and North-South Client-Facing Traffic

## Requirement Statement

The cabling infrastructure **SHALL** provide physically distinct optical pathways for east-west traffic between inference GPU compute nodes and service-layer components, and for north-south traffic between client-facing network tiers and the inference fabric. East-west pathways **SHALL** support a minimum aggregate capacity of 80% of the total fabric bisection bandwidth, and north-south pathways **SHALL** support a minimum aggregate capacity equal to the planned client ingress and egress rate plus 30% headroom.

## Rationale

Inference environments carry two distinct traffic profiles: east-west traffic for GPU-to-GPU and GPU-to-service communication, and north-south traffic for client request ingress and response egress. Sharing a single cabling pathway for both traffic types creates contention that increases client-facing latency during periods of high internal service communication. Physically distinct pathways ensure that client traffic quality is not degraded by internal fabric operations.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| East-west pathway aggregate capacity | Minimum 80% of fabric bisection bandwidth |
| North-south pathway aggregate capacity | Planned client rate plus 30% headroom |
| Pathway separation | Physically distinct east-west and north-south routes |
| Fiber type | Per IEEE 802.3df for the specified reach class |
| Minimum per-link data rate | 400 Gbps |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates physically distinct east-west and north-south optical pathways, east-west capacity at or above 80% of bisection bandwidth, north-south capacity at or above planned client rate plus 30%, and all links at 400 Gbps minimum.
2. **Partial Compliance:** Vendor provides logically distinct but partially shared physical pathways, or north-south headroom is between 15% and 30%.
3. **Non-Compliance:** Vendor does not separate east-west and north-south pathways, or north-south headroom is below 15%, or per-link rate is below 400 Gbps.

## Dependencies

- REQ-INF-CAB-001
- REQ-INF-CAB-008

## References

- IEEE 802.3df (Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet)
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
