# Requirement: REQ-INF-RDMA-005

## Title

Jumbo Frame Support for Inference RDMA Traffic

## Requirement Statement

All fabric paths carrying inference RDMA traffic **SHALL** support a minimum MTU of 9,000 bytes end-to-end, with MTU consistency verified on 100% of inference RDMA paths before production deployment.

## Rationale

RDMA performance improves significantly with larger frame sizes because each RDMA operation can transfer more data per packet, reducing per-packet overhead and increasing effective throughput. Inference tensor-parallel and KV-cache transfers benefit from jumbo frames just as training collective operations do. An MTU mismatch on any hop causes fragmentation (if DF bit is not set) or packet drops (if DF is set), both of which degrade RDMA throughput. MTU must be consistent across every hop in the inference RDMA path.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum MTU | 9,000 bytes on all RDMA-carrying interfaces |
| MTU consistency | Verified end-to-end on 100% of inference RDMA paths (NIC to NIC) |
| DF bit | Set on all RDMA packets to prevent fragmentation; oversized packets dropped with ICMP feedback |
| Verification method | Path MTU discovery or explicit MTU testing per hop |
| Non-RDMA traffic | Management and frontend traffic MAY use standard 1,500-byte MTU |

## Compliance Criteria

1. **Full Compliance:** All inference RDMA paths support 9,000-byte MTU; MTU is verified end-to-end on 100% of paths; DF bit is set; no fragmentation occurs on RDMA traffic.
2. **Partial Compliance:** MTU is configured at 9,000 but not verified end-to-end on all paths, or some paths have MTU below 9,000 (but at least 4,096).
3. **Non-Compliance:** RDMA traffic uses 1,500-byte MTU, or MTU mismatches cause fragmentation or drops on RDMA paths.

## Dependencies

- REQ-TRN-RDMA-012

## References

- IETF RFC 4821 — Packetization Layer Path MTU Discovery
- IEEE 802.3 — Ethernet frame size specifications
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
