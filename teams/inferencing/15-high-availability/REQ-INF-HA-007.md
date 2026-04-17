# Requirement: REQ-INF-HA-007

## Title

Fault Domain Segmentation to Prevent Regional Outages

## Requirement Statement

The network design **SHALL** segment fault domains so that a local hardware or software failure does not create a regional or site-wide inference outage, with each fault domain containing no more than 10% of total inference serving capacity.

## Rationale

If fault domains are too large, a single failure can remove a significant fraction of inference capacity, overwhelming remaining resources and causing cascading failures. Limiting each fault domain to no more than 10% of total capacity ensures that any single domain failure is absorbable by the remaining 90%+ capacity without triggering overload conditions or SLA breaches.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum domain size | No single fault domain contains more than 10% of total inference serving capacity |
| Domain boundaries | Aligned to physical boundaries (rack, row, pod) and network boundaries (leaf, spine plane) |
| Domain documentation | Each fault domain documented with: boundary definition, contained capacity, and blast-radius analysis |
| Cross-domain independence | No shared single point of failure between fault domains |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No fault domain contains more than 10% of total inference capacity; domains are aligned to physical and network boundaries; each domain is documented with blast-radius analysis; domains share no single points of failure.
2. **Partial Compliance:** Fault domains are defined but one or more domains contain between 10% and 20% of capacity, or domains share some infrastructure.
3. **Non-Compliance:** Fault domains are not defined, or a single domain contains more than 20% of inference capacity.

## Dependencies

- REQ-INF-HA-006

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/high-availability-convergence.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
