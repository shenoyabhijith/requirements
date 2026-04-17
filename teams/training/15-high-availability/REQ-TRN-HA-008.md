# Requirement: REQ-TRN-HA-008

## Title

Collective Communication Protection from Localized Failures

## Requirement Statement

Training workloads that depend on synchronized collective communication **SHALL** be protected from avoidable job-wide interruption due to localized network failures, with collective throughput recovering to at least 90% of the pre-failure rate within 5 seconds.

## Rationale

Distributed training collective operations (AllReduce, AllGather) involve thousands of GPUs that must synchronize at each gradient step. A localized failure — such as a single link or switch failure — affects only a subset of nodes, but if the failure causes enough packet loss or delay, the collective operation stalls across all participating GPUs, not just those directly affected. The network must ensure that localized failures are absorbed through redundancy and fast reconvergence so that collective operations degrade gracefully rather than failing entirely.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Job termination threshold | A single link or switch failure SHALL NOT cause training job termination |
| Collective throughput recovery | Collective throughput SHALL recover to at least 90% of pre-failure rate within 5 seconds |
| Failure scope | Protection applies to single link, single transceiver, and single switch failures |
| Node isolation prevention | No GPU compute node participating in an active collective SHALL become unreachable due to a single failure |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that a single link or switch failure does not terminate any active training job; collective throughput recovers to at least 90% within 5 seconds; no participating node becomes unreachable.
2. **Partial Compliance:** Training jobs survive single failures but throughput recovery takes 5-30 seconds, or recovery reaches only 80-89% of pre-failure rate.
3. **Non-Compliance:** A single link or switch failure causes training job termination, or collective throughput does not recover within 30 seconds.

## Dependencies

- REQ-TRN-HA-004
- REQ-TRN-HA-007
- REQ-TRN-PERF-004

## References

- RFC 5880 (Bidirectional Forwarding Detection (BFD))
- IETF draft-ietf-rtgwg-bgp-pic (BGP Prefix Independent Convergence)
- `research/topics/gpu-collective-operations.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
