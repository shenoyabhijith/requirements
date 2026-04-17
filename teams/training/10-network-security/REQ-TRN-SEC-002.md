# Requirement: REQ-TRN-SEC-002

## Title

Job-Domain Microsegmentation for Training Workloads

## Requirement Statement

The network infrastructure **SHALL** enforce per-training-job microsegmentation at the DPU or SmartNIC level, restricting each training job's collective operation traffic to only the GPU compute nodes assigned to that job, at 400 Gbps line rate without host CPU involvement.

## Rationale

Large training clusters run multiple concurrent jobs that share the same backend fabric. Without job-level microsegmentation, a fault or compromise in one training job can inject traffic into another job's collective operations, corrupting gradient data or stalling all-reduce operations. DPU-enforced per-job isolation prevents cross-job traffic leakage at the first hop, protecting long-running training jobs from interference and preserving job completion time.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Enforcement point | DPU or SmartNIC — no host CPU involvement |
| Filtering throughput | 400 Gbps line rate per node |
| Isolation granularity | Per-training-job — only nodes assigned to the same job may communicate on the backend fabric |
| Policy update latency | New job isolation policies applied within 5 seconds of job scheduling |
| Coverage | 100% of GPU compute nodes in the training cluster |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates DPU-enforced per-job traffic isolation at 400 Gbps line rate, with policy updates applied within 5 seconds of job scheduling and zero cross-job traffic leakage under test.
2. **Partial Compliance:** Vendor provides job isolation at the ToR or spine switch level rather than the DPU, or policy update latency exceeds 5 seconds, or isolation is achieved through VLAN assignment without DPU enforcement.
3. **Non-Compliance:** Vendor cannot restrict backend fabric traffic to job-assigned nodes, or relies on host-based software firewalls consuming CPU cycles for isolation.

## Dependencies

- REQ-TRN-SEC-001

## References

- NIST SP 800-207 (Zero Trust Architecture)
- `research/topics/network-security-zero-trust.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
