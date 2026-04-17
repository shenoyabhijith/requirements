# Requirement: REQ-INF-SF-001

## Title

Minimum Switching Fabric Bisection Bandwidth for Inferencing Workloads

## Requirement Statement

The switching fabric **SHALL** provide a minimum non-blocking bisection bandwidth of 400 Tbps across the GPU interconnect fabric to ensure that inferencing workloads can sustain full-rate concurrent model serving across all active GPU compute nodes.

## Rationale

Large-scale inferencing deployments serving multiple large language models simultaneously require high aggregate bandwidth to prevent network bottlenecks during batched inference operations. At 20,000 GPU scale, the switching fabric must sustain full bisection bandwidth to avoid degradation of token-generation throughput during peak demand periods where thousands of inference requests are processed concurrently.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum bisection bandwidth | 400 Tbps |
| Oversubscription ratio (leaf-to-spine) | 1:1 (non-blocking) |
| Per-port minimum line rate | 400 Gbps |
| Fabric latency (port-to-port, single hop) | Shall not exceed 2 microseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates non-blocking fabric architecture with measured bisection bandwidth meeting or exceeding 400 Tbps at full load, with port-to-port latency under 2 microseconds.
2. **Partial Compliance:** Fabric achieves 80-99% of specified bisection bandwidth under full load, or latency marginally exceeds 2 microseconds under sustained congestion.
3. **Non-Compliance:** Fabric cannot sustain 80% of specified bisection bandwidth, or exhibits oversubscription above 1.2:1 at the leaf-to-spine tier.

## Dependencies

- None

## References

- IEEE 802.3bs (400 Gigabit Ethernet)
- IEEE 802.3df (800 Gigabit Ethernet)
- OCP Future Technologies — AI Networking Specifications

---

*Author: Example Student*
*Team: Inferencing*
*Date Created: 2026-03-08*
*Last Updated: 2026-03-08*
*Status: Draft*
