# Requirement: REQ-TRN-QOS-015

## Title

MTU Policy Per Traffic Class

## Requirement Statement

The QoS design **SHALL** define and enforce a documented MTU policy per traffic class, with RDMA traffic at a minimum of 9,000 bytes, storage traffic at a minimum of 9,000 bytes, and management traffic at 1,500 bytes, verified end-to-end on 100% of paths.

## Rationale

Different traffic classes have different optimal MTU sizes. RDMA and storage traffic benefit from jumbo frames (9,000+ bytes) to reduce per-packet overhead and maximize throughput. Management and telemetry traffic uses standard 1,500-byte frames for maximum compatibility. If the QoS design does not define MTU per class, operators risk MTU mismatches at class boundaries — for example, a management packet accidentally entering an RDMA queue that expects jumbo frames, or an RDMA packet traversing a path where one hop has a 1,500-byte MTU. A documented and verified MTU policy prevents fragmentation, black-holing, and throughput degradation caused by MTU inconsistency.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA traffic MTU | Minimum 9,000 bytes end-to-end |
| Storage traffic MTU | Minimum 9,000 bytes end-to-end |
| Management/telemetry MTU | 1,500 bytes |
| CNP traffic MTU | 1,500 bytes (CNP packets are small by design) |
| Verification | MTU verified end-to-end per traffic class on 100% of paths |
| DF bit | Set on RDMA and storage traffic; oversized packets dropped with ICMP feedback |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** MTU is defined per traffic class; RDMA and storage at 9,000+ bytes; management at 1,500 bytes; MTU verified end-to-end on 100% of paths per class; DF bit set on jumbo-frame classes.
2. **Partial Compliance:** MTU policy is defined but not verified on all paths, or some paths have mismatched MTU within a class.
3. **Non-Compliance:** No per-class MTU policy exists, or all traffic uses a single MTU regardless of class.

## Dependencies

- REQ-TRN-QOS-002
- REQ-TRN-RDMA-012

## References

- IETF RFC 4821 — Packetization Layer Path MTU Discovery
- IEEE 802.3 — Ethernet frame size specifications
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
