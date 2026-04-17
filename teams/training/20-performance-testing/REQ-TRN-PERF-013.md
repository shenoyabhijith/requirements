# Requirement: REQ-TRN-PERF-013

## Title

Baseline Functional Verification Before Performance Testing

## Requirement Statement

Baseline testing **SHALL** verify link speed negotiation, packet integrity, routing adjacency correctness, MTU consistency across all paths, and end-to-end connectivity for every defined forwarding path before performance testing begins.

## Rationale

Performance test results are invalid if the underlying fabric has undetected functional defects such as a link operating at a reduced speed, an MTU mismatch causing fragmentation, a missing routing adjacency, or a broken forwarding path. These defects produce symptoms — throughput shortfalls, latency outliers, packet drops — that are indistinguishable from genuine performance limitations without prior baseline verification. Confirming functional correctness first ensures that performance measurements reflect actual fabric capability rather than configuration errors.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Link speed verification | 100% of fabric links confirmed at designed speed (400 Gbps or higher where specified) |
| Packet integrity | Zero CRC errors, FCS errors, or alignment errors on all links over a minimum 10-minute observation window |
| Routing adjacency | All expected BGP or IGP adjacencies confirmed as established and stable |
| MTU consistency | End-to-end path MTU verified at 9,000 bytes (jumbo frames) or the designed MTU on 100% of defined paths |
| End-to-end connectivity | Bidirectional reachability confirmed between all leaf switch pairs and all GPU compute node pairs in the test scope |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 100% of links at designed speed with zero integrity errors over a 10-minute window; all routing adjacencies are established; path MTU is consistent at the designed value across all paths; bidirectional connectivity is confirmed for all leaf pairs and GPU compute node pairs in scope.
2. **Partial Compliance:** Vendor completes baseline testing but one or more checks are performed on a sample rather than 100% of links/paths, or the observation window is shorter than 10 minutes.
3. **Non-Compliance:** Baseline functional verification is not performed before performance testing, or known functional defects are present when performance testing begins.

## Dependencies

- REQ-TRN-PERF-011
- REQ-TRN-PERF-012

## References

- IEEE 802.3bs — 200 Gbps and 400 Gbps Ethernet
- IETF RFC 4821 — Packetization Layer Path MTU Discovery
- `research/topics/performance-testing-acceptance.md`
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
