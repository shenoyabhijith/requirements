# Requirement: REQ-TRN-GPU-002

## Title

Backend and Frontend Network Separation for Training

## Requirement Statement

The network infrastructure **SHALL** provide physical separation between backend collective-operation traffic and frontend service, storage, and management traffic, with no shared links or forwarding paths between the backend and frontend domains.

## Rationale

Training collective operations such as all-reduce are extremely sensitive to jitter and congestion. A single dropped packet during an all-reduce can stall gradient synchronization across thousands of GPUs, extending job completion time. When storage I/O, scheduling, and API traffic share the same physical links as collective traffic, unpredictable congestion from non-GPU workloads can trigger PFC pause storms on the backend fabric. Physical separation eliminates this risk entirely and is the recommended approach for large-scale training clusters.

## Category

- **Domain:** GPU Interconnect
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Shared physical links between backend and frontend | Zero |
| Backend network transport | Lossless Ethernet (PFC + ECN + DCQCN enabled) |
| Frontend network transport | Standard routed Ethernet (lossy) |
| Minimum distinct physical network domains | 2 (backend GPU fabric, frontend service network) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates physically separate backend and frontend networks with dedicated switches, cabling, and NICs for each domain, verified under simultaneous all-reduce and frontend storage I/O traffic load.
2. **Partial Compliance:** Vendor provides logical separation on shared physical infrastructure with strict traffic isolation guarantees, but cannot demonstrate zero cross-domain impact under worst-case concurrent load.
3. **Non-Compliance:** Backend and frontend traffic share physical links without isolation, or frontend congestion measurably impacts backend collective-operation throughput or latency.

## Dependencies

- REQ-TRN-GPU-001

## References

- IEEE 802.1Q (VLAN tagging)
- `research/topics/gpu-collective-operations.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
