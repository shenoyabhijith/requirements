# Requirement: REQ-TRN-PERF-004

## Title

Training Job Continuity Under Single Link Failure

## Requirement Statement

During an active distributed training job running at 50% of rated collective throughput, a single link failure SHALL NOT cause job termination; the fabric SHALL reconverge and collective throughput SHALL recover to at least 90% of the pre-failure rate within 5 seconds of the failure event.

## Rationale

Distributed training jobs for large models represent hours to days of sunk GPU compute investment; an untested failover path that terminates a job wastes the entire elapsed compute budget and requires a restart from the last checkpoint. At 20,000 GPU scale, hardware link failures occur regularly over the multi-day duration of typical training runs. Validating job continuity and throughput recovery under link failure at 50% load ensures that production operating conditions — not just idle or lightly loaded states — are covered by the acceptance test. The 5-second recovery target is derived from the BFD + BGP PIC reconvergence capability documented in the high-availability research brief.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load during failure injection | 50% of rated collective throughput |
| Failure scenario | Single link failure (any fabric link) |
| Job termination requirement | Zero job terminations permitted |
| Collective throughput recovery target | ≥ 90% of pre-failure rate |
| Maximum time to throughput recovery | 5 seconds from failure event |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that a distributed training job continues without termination across a single link failure, with NCCL benchmark logs showing collective throughput recovering to ≥ 90% of the pre-failure rate within 5 seconds, at 50% of rated collective throughput load.
2. **Partial Compliance:** Vendor demonstrates job continuity across a single link failure but throughput recovery takes 5–30 seconds, or recovery reaches only 80–89% of the pre-failure rate.
3. **Non-Compliance:** Vendor cannot demonstrate job continuity under link failure, the training job terminates following a single link failure, or throughput recovery takes longer than 30 seconds.

## Dependencies

- REQ-TRN-PERF-001
- REQ-TRN-PERF-003

## References

- IETF RFC 5880/5881 — Bidirectional Forwarding Detection (BFD)
- draft-ietf-rtgwg-bgp-pic — BGP Prefix Independent Convergence
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
