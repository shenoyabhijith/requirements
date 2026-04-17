# Requirement: REQ-TRN-GPU-003

## Title

Jumbo Frame Support on Backend Interfaces for Training

## Requirement Statement

The backend network **SHALL** support a minimum maximum transmission unit (MTU) of 9000 bytes on all NIC interfaces and 9216 bytes on all switch interfaces, configured consistently end-to-end across the entire GPU interconnect fabric.

## Rationale

Training collective operations transfer large gradient buffers and model parameter blocks between GPU compute nodes. Jumbo frames reduce the packet count and per-packet header overhead for these large transfers, improving effective throughput for all-reduce and all-gather operations. The 9216-byte switch MTU provides encapsulation headroom without fragmenting the 9000-byte NIC payload. Inconsistent MTU across any hop in the fabric causes silent drops or fragmentation that triggers RDMA transport retransmissions, stalling collective operations across the entire GPU fleet.

## Category

- **Domain:** GPU Interconnect
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum NIC MTU | 9000 bytes |
| Minimum switch MTU | 9216 bytes |
| MTU consistency | End-to-end on all backend fabric interfaces |
| Path MTU discovery | Supported on all backend interfaces |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 9000-byte MTU on all backend NICs and 9216-byte MTU on all backend switch interfaces, with end-to-end jumbo frame forwarding verified across the full fabric path under sustained all-reduce traffic without fragmentation.
2. **Partial Compliance:** NIC and switch MTU meet the minimum values, but end-to-end consistency is not verified across all paths, or path MTU discovery is not supported.
3. **Non-Compliance:** Any backend NIC interface supports less than 9000-byte MTU, or any backend switch interface supports less than 9216-byte MTU.

## Dependencies

- REQ-TRN-GPU-001

## References

- IETF RFC 1191 (Path MTU Discovery)
- IEEE 802.3 (Ethernet frame format)
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
