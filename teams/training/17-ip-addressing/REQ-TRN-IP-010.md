# Requirement: REQ-TRN-IP-010

## Title

Route Summarization at Fabric Tier Boundaries

## Requirement Statement

The addressing plan **SHALL** support route summarization at each fabric tier boundary (leaf-to-spine, spine-to-super-spine) to limit the number of prefixes advertised between tiers.

## Rationale

At 30,000 GPU scale the fabric contains hundreds of leaf switches, each originating multiple prefixes for compute, storage, and management subnets. Without summarization, spine and super-spine switches must carry the full set of individual prefixes, increasing routing table size, BGP convergence time, and memory consumption on control-plane processors. Summarizable address allocation keeps the routing table compact, accelerates convergence after failures, and reduces the blast radius of route churn — all of which protect training job continuity by minimizing the duration and scope of forwarding disruptions.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Summarization points | Leaf-to-spine and spine-to-super-spine tier boundaries |
| Address alignment | Subnet allocations aligned to summarizable boundaries per pod or rack group |
| Routing table reduction | Spine switches receive summarized prefixes rather than individual leaf subnets where topology permits |
| Applicable address families | IPv4 and IPv6 |

## Compliance Criteria

1. **Full Compliance:** Vendor address plan demonstrates that subnets are allocated on boundaries that allow summarization at each fabric tier; spine switches receive summarized prefixes from leaf tiers; the plan documents summarization points and the resulting prefix count reduction for both IPv4 and IPv6 where deployed.
2. **Partial Compliance:** Vendor address plan supports summarization at one tier boundary but not all, or some address blocks are not aligned to summarizable boundaries requiring host routes at higher tiers.
3. **Non-Compliance:** Vendor address plan does not align allocations to summarizable boundaries, or all individual prefixes are advertised unsummarized across tier boundaries.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-003

## References

- RFC 4632 — Classless Inter-domain Routing (CIDR)
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
