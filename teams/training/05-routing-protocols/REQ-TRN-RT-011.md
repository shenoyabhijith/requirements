# Requirement: REQ-TRN-RT-011

## Title

Prefix Filtering Aligned to Address Hierarchy at Tier Boundaries

## Requirement Statement

The routing design **SHALL** enforce prefix filters at each fabric tier boundary (leaf-to-spine, spine-to-super-spine) that accept only prefixes matching the address hierarchy defined in the IP addressing plan, rejecting unexpected or more-specific routes within 1 second of receipt.

## Rationale

A hierarchical address plan is only effective if the routing layer enforces it. Without prefix filters at tier boundaries, a misconfigured leaf switch can advertise host routes or spurious prefixes that bypass summarization, pollute routing tables across the fabric, and cause traffic black-holes or suboptimal forwarding. At 20,000 to 30,000 GPU scale, a single leaf injecting thousands of unexpected routes can destabilize BGP convergence fabric-wide, stalling collective operations and increasing job completion time for every active training job.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Filter enforcement points | Leaf-to-spine and spine-to-super-spine tier boundaries |
| Filter alignment | Prefix lists derived from the documented IP addressing hierarchy |
| Rejection behavior | Unexpected or more-specific prefixes rejected within 1 second of receipt |
| Filter coverage | 100% of BGP sessions at tier boundaries protected by prefix filters |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates prefix filters on 100% of BGP sessions at each fabric tier boundary; filters accept only prefixes consistent with the documented address hierarchy; unexpected or more-specific routes are rejected within 1 second; filter policy is derived from or validated against the IP addressing plan.
2. **Partial Compliance:** Vendor applies prefix filters at some tier boundaries but not all, or filters are statically defined without alignment to the documented address hierarchy.
3. **Non-Compliance:** Vendor does not implement prefix filters at fabric tier boundaries, or BGP sessions accept arbitrary prefix advertisements without restriction.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-RT-001

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- RFC 7454 — BGP Operations and Security (prefix filtering guidance)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
