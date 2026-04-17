# Requirement: REQ-INF-PERF-017

## Title

Switch Failure Recovery During Active Inference Serving

## Requirement Statement

During active inference serving at 50% of rated frontend throughput, a single switch failure **SHALL** result in fabric reconvergence and traffic redistribution within 5 seconds, with sustained inference throughput recovering to at least 90% of the pre-failure rate within 10 seconds.

## Rationale

Training has explicit switch failure recovery requirements (TRN-PERF-009) but inferencing only covers link failure (INF-PERF-005). A switch failure is a higher-impact event — it affects all links on the switch simultaneously and removes a larger fraction of fabric capacity. Inference services must survive switch failures with bounded disruption, and the recovery must be validated under production-representative load. Without this test, a switch failure during production inference serving may cause cascading overload on surviving paths that was never tested.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load during failure | 50% of rated frontend aggregate throughput |
| Failure scenario | Single leaf switch failure or single spine switch failure |
| Maximum reconvergence time | 5 seconds from failure event |
| Throughput recovery target | At least 90% of pre-failure rate |
| Maximum time to throughput recovery | 10 seconds from failure event |
| Request drop rate during recovery | Less than 1% of in-flight requests |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fabric reconverges within 5 seconds of switch failure; inference throughput recovers to at least 90% within 10 seconds; request drop rate is below 1%; tested under 50% frontend load for both leaf and spine failure scenarios.
2. **Partial Compliance:** Reconvergence takes 5-15 seconds, or throughput recovery reaches only 80-89%, or only one switch failure type (leaf or spine) is tested.
3. **Non-Compliance:** Reconvergence exceeds 15 seconds, or throughput recovery is below 80%, or switch failure testing is not performed.

## Dependencies

- REQ-INF-PERF-005
- REQ-INF-HA-001

## References

- IETF RFC 5880 — Bidirectional Forwarding Detection (BFD)
- IETF draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- `research/topics/performance-testing-acceptance.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
