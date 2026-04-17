# Requirement: REQ-INF-HA-004

## Title

Elimination of Single-Element Dependencies in Inference Path

## Requirement Statement

The inference platform **SHALL NOT** depend on any single load balancer, gateway, service node, or fabric element whose failure would cause inference service unavailability.

## Rationale

Inference services serve external clients who expect continuous availability. A dependency on any single element — one load balancer, one gateway, one service node — means that element's failure causes a complete service outage. This is unacceptable for production inference serving where SLAs typically require 99.99% or higher availability. Every element in the inference path must be redundant or the service must be architected to survive that element's loss.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load balancer | Minimum active-active or active-standby pair |
| Gateway/border | Minimum 2 independent gateways with no shared failure domain |
| Service nodes | Each model served by backends across at least 2 independent failure domains |
| Fabric elements | No single switch whose failure isolates any inference service endpoint |
| SPOF audit | Documented single-point-of-failure analysis with mitigation for every identified risk |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No single element failure causes inference service unavailability; load balancers, gateways, service nodes, and fabric elements are all redundant; a documented SPOF analysis with mitigations is provided.
2. **Partial Compliance:** Most elements are redundant but one element (e.g., a shared management node) remains a single point of failure with documented risk acceptance.
3. **Non-Compliance:** One or more single points of failure exist without documentation or mitigation.

## Dependencies

- REQ-INF-HA-002

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
