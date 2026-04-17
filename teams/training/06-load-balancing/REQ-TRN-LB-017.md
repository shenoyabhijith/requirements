# Requirement: REQ-TRN-LB-017

## Title

Resilient ECMP Hashing During Link Failures

## Requirement Statement

The switching fabric **SHALL** support resilient ECMP hashing that maintains existing flow-to-path assignments for unaffected paths when a link failure removes one or more equal-cost paths, limiting flow reassignment to only those flows previously mapped to the failed path.

## Rationale

Standard ECMP rehashes all flows across the remaining paths when a link fails, causing widespread flow reassignment and transient packet reordering across the fabric. In a GPU compute environment running RDMA collective operations, mass flow reassignment triggers reordering that degrades RoCEv2 throughput and can stall in-progress training jobs. Resilient hashing preserves the path assignment for flows on healthy links and only remaps flows that were using the failed link, minimizing disruption to active workloads during failure events.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Flow reassignment scope | Only flows mapped to the failed path are reassigned; all other flow-to-path mappings are preserved |
| Convergence time | Flow reassignment completes within 50 milliseconds of link failure detection |
| Restoration behavior | When a failed link recovers, new flows MAY use the restored path but existing flow mappings SHALL NOT be disrupted |
| Flow table capacity | Resilient hash table supports a minimum of 1,000,000 concurrent flow entries |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that a link failure reassigns only flows mapped to the failed path while preserving all other flow-to-path assignments; reassignment completes within 50 milliseconds; link restoration does not disrupt existing flow mappings; resilient hash table supports at least 1,000,000 concurrent flows.
2. **Partial Compliance:** Vendor supports resilient hashing but reassignment time exceeds 50 milliseconds, or link restoration causes partial flow disruption, or hash table capacity is below 1,000,000 entries.
3. **Non-Compliance:** Vendor uses standard ECMP rehashing that reassigns all flows upon any link failure, or does not support resilient hashing.

## Dependencies

- REQ-TRN-LB-013
- REQ-TRN-LB-014

## References

- RFC 2992 — Analysis of an Equal-Cost Multi-Path Algorithm
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/adaptive-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
