# Requirement: REQ-TRN-RDMA-012

## Title

Jumbo Frame Support for RDMA Traffic

## Requirement Statement

All fabric paths carrying RDMA traffic **SHALL** support a minimum MTU of 9,000 bytes end-to-end, with MTU consistency verified across 100% of hops from source NIC to destination NIC.

## Rationale

RDMA collective operations transfer large gradient payloads that benefit from jumbo frames to reduce per-packet overhead and increase effective throughput. An MTU mismatch at any hop in the path causes either packet fragmentation (which degrades RDMA performance severely) or silent packet drops if fragmentation is disabled. At 20,000-GPU scale, even a single switch or NIC with a mismatched MTU can create hard-to-diagnose performance degradation affecting an entire rail or pod. Requiring end-to-end MTU consistency with explicit verification prevents this class of misconfiguration.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum MTU | 9,000 bytes on all interfaces carrying RDMA traffic |
| End-to-end consistency | MTU **SHALL** be identical on all hops: source NIC, leaf switch, spine switch, superspine switch (if present), and destination NIC |
| Scope | 100% of fabric paths carrying RDMA traffic, including all ECMP paths |
| Verification method | End-to-end path MTU discovery or equivalent probe-based verification confirming 9,000-byte frames traverse all hops without fragmentation or drops |
| Fragmentation | IP fragmentation **SHALL NOT** be relied upon for RDMA traffic; the Don't Fragment (DF) bit **SHALL** be set on all RoCEv2 packets |
| Control plane MTU | Control plane interfaces (BGP, telemetry) **MAY** use standard 1,500-byte MTU |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates 9,000-byte MTU configured and operational on all interfaces carrying RDMA traffic across all fabric tiers; end-to-end path MTU verification confirms no fragmentation or drops for 9,000-byte frames on all ECMP paths; DF bit is set on all RoCEv2 packets; MTU consistency is documented across all hops.
2. **Partial Compliance:** Vendor supports 9,000-byte MTU on most interfaces but MTU is inconsistent on some hops, or end-to-end verification is not performed on all ECMP paths.
3. **Non-Compliance:** Vendor does not support 9,000-byte MTU on all RDMA fabric paths, or RDMA traffic relies on IP fragmentation for delivery.

## Dependencies

- REQ-TRN-RDMA-002
- REQ-TRN-RDMA-007

## References

- IETF RFC 1191 — Path MTU Discovery
- IETF RFC 4821 — Packetization Layer Path MTU Discovery
- InfiniBand Trade Association — RoCEv2 Specification
- `research/topics/lossless-ethernet.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
