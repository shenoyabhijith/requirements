# Requirement: REQ-INF-PERF-005

## Title

Single Link Failure Recovery During Active Inference Serving

## Requirement Statement

During active inference serving at 50% of rated frontend throughput, a single link failure SHALL result in fabric reconvergence within 1 second, with sustained throughput recovering to at least 95% of the pre-failure rate within 5 seconds of the failure event.

## Rationale

Inferencing services must remain continuously available to end users; an untested failover path that causes a multi-second outage violates the availability expectations of production LLM APIs. Unlike training jobs, inference serving cannot pause and resume — in-flight requests are dropped and new requests accumulate during any reconvergence gap. The 1-second reconvergence target reflects achievable BGP PIC + BFD performance and ensures that the tail of dropped requests during a link failure is bounded. Testing at 50% load provides a realistic production operating point while maintaining headroom for traffic rerouting onto surviving paths.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load during failure injection | 50% of rated frontend aggregate throughput |
| Failure scenario | Single link failure (any fabric link) |
| Maximum reconvergence time | 1 second from failure event |
| Throughput recovery target | ≥ 95% of pre-failure rate |
| Maximum time to throughput recovery | 5 seconds from failure event |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates fabric reconvergence within 1 second and throughput recovery to ≥ 95% of pre-failure rate within 5 seconds following a single link failure under 50% frontend load, with timestamped traffic measurements and failure event logs provided.
2. **Partial Compliance:** Vendor demonstrates reconvergence within 1–5 seconds or throughput recovery to 85–94% of pre-failure rate within 5 seconds; or results are provided only at low load (< 30%) rather than 50%.
3. **Non-Compliance:** Vendor cannot demonstrate reconvergence timing under link failure, or reconvergence takes longer than 5 seconds, or throughput recovery falls below 85% of the pre-failure rate.

## Dependencies

- REQ-INF-PERF-001
- REQ-INF-PERF-002

## References

- IETF RFC 5880/5881 — Bidirectional Forwarding Detection (BFD)
- draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- IETF RFC 4724 — Graceful Restart Mechanism for BGP
- `research/topics/performance-testing-acceptance.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
