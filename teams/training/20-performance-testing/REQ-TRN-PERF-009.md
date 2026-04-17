# Requirement: REQ-TRN-PERF-009

## Title

Switch Failure Recovery Without Training Job Termination

## Requirement Statement

During an active distributed training job running at 50% of rated collective throughput, a single switch failure SHALL NOT cause job termination; collective throughput SHALL recover to at least 80% of the pre-failure rate within 30 seconds of the failure event.

## Rationale

A switch failure is a more severe fault than a link failure and carries a higher risk of training job termination because it simultaneously removes multiple fabric paths. At 20,000 GPU scale, switch failures occur over the multi-day span of typical training runs; every job termination wastes all compute hours elapsed since the last checkpoint and requires operator intervention to restart. The 30-second recovery window accounts for the additional reconvergence time required when multiple paths fail simultaneously, and the 80% throughput recovery target — lower than the link-failure equivalent — reflects the reduced path diversity available after a switch loss while still ensuring training can continue rather than stalling.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Load during failure injection | 50% of rated collective throughput |
| Failure scenario | Single switch failure (any fabric switch) |
| Job termination requirement | Zero job terminations permitted |
| Collective throughput recovery target | ≥ 80% of pre-failure rate |
| Maximum time to throughput recovery | 30 seconds from failure event |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that a distributed training job continues without termination across a single switch failure, with NCCL benchmark logs showing collective throughput recovering to ≥ 80% of the pre-failure rate within 30 seconds, under 50% collective throughput load.
2. **Partial Compliance:** Vendor demonstrates job continuity across a single switch failure but throughput recovery takes 30–120 seconds, or recovery reaches only 60–79% of the pre-failure rate within 30 seconds.
3. **Non-Compliance:** Vendor cannot demonstrate job continuity under switch failure, the training job terminates following a single switch failure, or throughput recovery takes longer than 120 seconds.

## Dependencies

- REQ-TRN-PERF-001
- REQ-TRN-PERF-004

## References

- IETF RFC 5880/5881 (Bidirectional Forwarding Detection (BFD))
- IETF RFC 4724 (Graceful Restart Mechanism for BGP)
- draft-ietf-rtgwg-bgp-pic (BGP Prefix Independent Convergence)
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
