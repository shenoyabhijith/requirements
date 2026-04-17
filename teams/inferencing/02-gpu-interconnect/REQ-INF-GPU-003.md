# Requirement: REQ-INF-GPU-003

## Title

Jumbo Frame Support on Backend Interfaces for Inferencing

## Requirement Statement

The backend network **SHALL** support a minimum maximum transmission unit (MTU) of 9000 bytes on all NIC interfaces and 9216 bytes on all switch interfaces, configured end-to-end across the GPU interconnect fabric.

## Rationale

Inferencing workloads transferring model activations and intermediate tensors between GPU compute nodes benefit from larger frame sizes that reduce per-packet overhead and decrease NIC interrupt rates. Jumbo frames improve effective throughput for RDMA transfers by reducing the ratio of header bytes to payload bytes. The 9216-byte switch MTU provides headroom for encapsulation headers such as VXLAN without fragmenting the 9000-byte NIC MTU. Inconsistent MTU configuration across the fabric causes silent packet drops or fragmentation that degrades RDMA performance.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum NIC MTU | 9000 bytes |
| Minimum switch MTU | 9216 bytes |
| MTU consistency | End-to-end on all backend fabric interfaces |
| Path MTU discovery | Supported on all backend interfaces |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 9000-byte MTU on all backend NICs and 9216-byte MTU on all backend switch interfaces, with end-to-end jumbo frame forwarding verified across the full fabric path without fragmentation.
2. **Partial Compliance:** NIC and switch MTU meet the minimum values, but end-to-end MTU consistency is not verified across all paths, or path MTU discovery is not supported.
3. **Non-Compliance:** Any backend NIC interface supports less than 9000-byte MTU, or any backend switch interface supports less than 9216-byte MTU.

## Dependencies

- REQ-INF-GPU-001

## References

- IETF RFC 1191 (Path MTU Discovery)
- IEEE 802.3 (Ethernet frame format)
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
