# Requirement: REQ-INF-GPU-002

## Title

Backend and Frontend Network Separation for Inferencing

## Requirement Statement

The network infrastructure **SHALL** provide physical or logical separation between backend GPU-to-GPU interconnect traffic and frontend service traffic, ensuring zero shared links or forwarding paths between the two domains.

## Rationale

Inferencing workloads require predictable backend network behavior for model-parallel and pipeline-parallel communication between GPU compute nodes. When API traffic, storage I/O, and scheduling traffic share the same network links as GPU-to-GPU traffic, unpredictable congestion spikes degrade tail latency and increase time to first token. Physical or strict logical separation ensures that frontend traffic bursts cannot trigger Priority-based Flow Control pauses on the backend fabric, protecting inference-serving quality of service.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Shared links between backend and frontend | Zero |
| Backend network transport | Lossless Ethernet (PFC + ECN enabled) |
| Frontend network transport | Standard routed Ethernet (lossy) |
| Minimum distinct network domains | 2 (backend GPU fabric, frontend service network) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates physically separate or logically isolated backend and frontend networks with no shared links, forwarding paths, or buffer pools between the two domains, verified under simultaneous backend and frontend traffic load.
2. **Partial Compliance:** Vendor provides logical separation via VRFs or DSCP markings on shared physical infrastructure, but can demonstrate that frontend traffic cannot trigger PFC pauses or consume buffer allocated to backend traffic.
3. **Non-Compliance:** Backend and frontend traffic share links, buffer pools, or forwarding paths without isolation mechanisms, or frontend congestion measurably impacts backend GPU-to-GPU communication latency.

## Dependencies

- REQ-INF-GPU-001

## References

- IEEE 802.1Q (VLAN tagging for logical separation)
- `research/topics/gpu-collective-operations.md`
- `research/topics/rail-optimized-topologies.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
