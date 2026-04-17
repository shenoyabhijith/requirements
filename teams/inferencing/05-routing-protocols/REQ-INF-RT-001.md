# Requirement: REQ-INF-RT-001

## Title

Sub-Second Convergence for Inference Request Continuity

## Requirement Statement

The fabric **SHALL** restore full forwarding to all affected prefixes within 200 milliseconds of a single link or single node failure, limiting inference request failures to no more than 1 second of disruption as measured at the application layer.

## Rationale

Inferencing workloads serve real-time request-response traffic where every millisecond of forwarding disruption translates directly into failed requests, increased tail latency, and degraded tokens-per-second throughput visible to end users. Unlike training jobs that can checkpoint and resume, inference requests in flight during a convergence event are lost. Sub-second convergence ensures that client-facing SLAs are maintained even during single-failure events across the fabric.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Failure detection time | 150 milliseconds or less via hardware-offloaded BFD |
| Forwarding restoration | 200 milliseconds or less for all affected prefixes |
| Application-layer disruption | 1 second or less of inference request failures |
| Failure scope | Single link or single node failure at any fabric tier |
| Prefix independence | Convergence time independent of routing table size |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates forwarding restoration within 200 ms after a single link or node failure at any tier; application-layer inference request disruption does not exceed 1 second; convergence time is independent of prefix count.
2. **Partial Compliance:** Vendor achieves sub-second forwarding restoration but exceeds 200 ms, or convergence time scales with prefix count.
3. **Non-Compliance:** Vendor cannot restore forwarding within 1 second of a single failure, or convergence causes widespread request failures exceeding 1 second.

## Dependencies

- None

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- RFC 5880/5881 — Bidirectional Forwarding Detection
- draft-ietf-rtgwg-bgp-pic-23 — BGP Prefix Independent Convergence
- `research/topics/high-availability-convergence.md`
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
