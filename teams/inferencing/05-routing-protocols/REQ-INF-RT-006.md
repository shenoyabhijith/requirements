# Requirement: REQ-INF-RT-006

## Title

BGP Community-Based Traffic Steering for Multi-Model Inference

## Requirement Statement

The routing architecture **SHOULD** support BGP community-based traffic steering to direct inference requests to specific model-serving clusters or GPU pools based on route attributes, supporting a minimum of 50 distinct community values.

## Rationale

Large inference platforms serve many models across different GPU pools — some models require specific GPU types (H100 vs B200), some are pinned to specific pods for data locality, and some are replicated across multiple locations for redundancy. BGP communities provide a scalable mechanism to tag routes with model or pool identity, enabling policy-based routing decisions at the border without requiring per-model static routes. This allows the orchestration layer to influence traffic steering by manipulating route attributes rather than reconfiguring forwarding paths.

## Category

- **Domain:** Routing Protocols
- **Priority:** Medium
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Community support | Minimum 50 distinct BGP community values for model/pool identification |
| Community format | Standard (RFC 1997), extended (RFC 4360), or large (RFC 8092) communities |
| Policy actions | Route filtering, local preference adjustment, and next-hop selection based on community value |
| Automation | Community assignment automatable via API or orchestrator integration |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** At least 50 BGP community values supported; communities used for route filtering and traffic steering; community assignment automatable; standard, extended, or large community format supported.
2. **Partial Compliance:** Community-based steering is supported but with fewer than 50 values, or automation is not available.
3. **Non-Compliance:** No BGP community support for traffic steering, or all inference traffic uses static routing to model clusters.

## Dependencies

- REQ-INF-RT-004

## References

- RFC 1997 — BGP Communities Attribute
- RFC 4360 — BGP Extended Communities Attribute
- RFC 8092 — BGP Large Communities Attribute
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
