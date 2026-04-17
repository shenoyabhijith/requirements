# Requirement: REQ-TRN-GPU-008

## Title

Backend Network Fault Isolation for Training Jobs

## Requirement Statement

The backend network **SHALL NOT** allow a failure in one rail or pod to propagate beyond that failure domain, and the network shall support a mean time to recovery not exceeding 12 minutes for single-component failures.

## Rationale

At 20,000 GPU scale, hardware failures occur approximately every 1-2 hours. Training jobs spanning thousands of GPUs are particularly vulnerable to network failures because a single stalled GPU stalls the entire distributed training job. Containing failures within a rail or pod boundary limits the blast radius to a manageable subset of GPUs, allowing the job scheduler to reassign affected GPUs or restart only the impacted portion of the training job. The 12-minute MTTR target aligns with production cluster recovery benchmarks and minimizes wasted GPU-hours per failure event.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Failure domain boundary | Single rail or single pod |
| Cross-domain failure propagation | Zero |
| Mean time to recovery (single component) | Not exceeding 12 minutes |
| PFC pause propagation | Contained within the failure domain |
| Maximum GPUs affected by single switch failure | Limited to GPUs at one rail position within affected pod |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that a single switch or link failure does not propagate beyond the affected rail or pod, and recovery completes within 12 minutes, verified by injecting failures during sustained all-reduce traffic.
2. **Partial Compliance:** Failure containment is achieved but MTTR is between 12 and 20 minutes, or brief transient disruption (less than 1 second) is observed in adjacent domains during convergence.
3. **Non-Compliance:** Failures propagate beyond the affected rail or pod, or MTTR exceeds 20 minutes, or PFC pause storms spread to unaffected domains.

## Dependencies

- REQ-TRN-GPU-002
- REQ-TRN-GPU-007

## References

- `research/topics/rail-optimized-topologies.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
