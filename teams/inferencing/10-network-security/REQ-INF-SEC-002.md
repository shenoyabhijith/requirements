# Requirement: REQ-INF-SEC-002

## Title

East-West Microsegmentation Policy Enforcement

## Requirement Statement

The network infrastructure **SHALL** enforce east-west microsegmentation policies at the DPU or SmartNIC level, providing L3/L4 stateful packet filtering at 400 Gbps line rate per GPU compute node without consuming host CPU cycles.

## Rationale

Inferencing clusters serve multiple tenants whose traffic traverses shared fabric links. Without microsegmentation, a compromised node can access thousands of GPU peers across the cluster. DPU-enforced microsegmentation limits lateral movement by filtering traffic at the first network hop, protecting tenant workloads and model-serving endpoints without adding latency to inference requests or reducing GPU utilization through CPU-based firewalling.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Enforcement point | DPU or SmartNIC — no host CPU involvement |
| Filtering throughput | 400 Gbps line rate per node |
| Policy granularity | L3/L4 stateful filtering (source/destination IP, port, protocol) |
| Policy scale | Minimum of 1,000 active rules per DPU |
| Coverage | 100% of GPU compute nodes in the inferencing cluster |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates DPU or SmartNIC-enforced L3/L4 microsegmentation at 400 Gbps line rate with zero host CPU utilization for policy enforcement, supporting at least 1,000 active rules per node.
2. **Partial Compliance:** Vendor provides microsegmentation at the ToR switch level rather than the DPU, or filtering throughput falls below 400 Gbps, or host CPU is partially consumed for policy enforcement.
3. **Non-Compliance:** Vendor relies on host-based software firewalls consuming CPU cycles, or cannot provide per-node east-west traffic filtering.

## Dependencies

- REQ-INF-SEC-001

## References

- NIST SP 800-207 — Zero Trust Architecture
- `research/topics/network-security-zero-trust.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
