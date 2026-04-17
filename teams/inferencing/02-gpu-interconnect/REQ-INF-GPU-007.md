# Requirement: REQ-INF-GPU-007

## Title

Backend Network Fault Isolation for Inferencing

## Requirement Statement

The backend network **SHALL NOT** allow a failure in one rail or pod to affect GPU-to-GPU communication in other rails or pods, ensuring that failure domains are contained within a single rail or pod boundary.

## Rationale

At 20,000 GPU scale, hardware failures occur approximately every 1-2 hours. Without fault isolation, a single switch or link failure can cascade across the backend fabric, disrupting inferencing workloads far beyond the directly affected components. Rail-based and pod-based failure containment ensures that inference requests can be rerouted to healthy GPU compute nodes while the affected domain is repaired, maintaining overall cluster throughput and service-level objectives for inference latency.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Failure domain boundary | Single rail or single pod |
| Cross-domain failure propagation | Zero (failures must not propagate) |
| Maximum GPUs affected by single switch failure | Limited to GPUs at one rail position within affected pod |
| PFC pause propagation | Contained within the failure domain |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that a single switch or link failure in one rail or pod does not degrade GPU-to-GPU communication in other rails or pods, verified by injecting failures during sustained inferencing traffic and measuring zero impact on unaffected domains.
2. **Partial Compliance:** Failure is mostly contained but brief transient disruption (less than 1 second) is observed in adjacent rails or pods during failover convergence.
3. **Non-Compliance:** A switch or link failure in one rail or pod measurably degrades communication in other rails or pods, or PFC pause storms propagate beyond the failure domain.

## Dependencies

- REQ-INF-GPU-002
- REQ-INF-GPU-006

## References

- `research/topics/rail-optimized-topologies.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
