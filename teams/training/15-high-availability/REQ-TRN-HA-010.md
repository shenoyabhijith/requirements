# Requirement: REQ-TRN-HA-010

## Title

Redundant Rail or Plane-Based Network Approaches

## Requirement Statement

The design **MAY** use redundant rail-based or plane-based network approaches where required to improve resiliency for distributed training traffic, with failure of one rail or plane reducing per-node bandwidth by no more than 1/N where N is the number of rails or planes.

## Rationale

Rail-optimized topologies partition GPU NICs across independent network planes (rails), providing inherent failure isolation — a failure in one rail does not affect traffic in other rails. Plane-based redundancy provides similar benefits at the spine tier. These approaches improve resiliency by ensuring that a single failure affects only a fraction of each node's aggregate bandwidth rather than all of it. While not mandatory for all deployments, rail or plane redundancy is a proven approach at scale and should be supported where the workload and topology justify it.

## Category

- **Domain:** High Availability
- **Priority:** Medium
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Rail independence | Each rail SHALL be an independent failure domain with no shared forwarding state between rails |
| Plane independence | Each fabric plane SHALL operate as an independent forwarding domain |
| Cross-rail/plane failover | If cross-rail or cross-plane failover is supported, the scope and duration SHALL be documented and bounded |
| Bandwidth preservation | Failure of one rail or plane SHALL reduce per-node bandwidth by no more than 1/N where N is the number of rails or planes |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor implements rail-based or plane-based redundancy with independent failure domains; failure of one rail or plane reduces per-node bandwidth by no more than 1/N; cross-rail failover behavior is documented.
2. **Partial Compliance:** Rail or plane redundancy is implemented but failure domains share some common infrastructure (e.g., shared management plane), or bandwidth impact exceeds 1/N.
3. **Non-Compliance:** Rail or plane redundancy is not available where the design requires it, or all network paths share a single failure domain.

## Dependencies

- REQ-TRN-HA-001
- REQ-TRN-HA-005

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- `research/topics/rail-optimized-topologies.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
