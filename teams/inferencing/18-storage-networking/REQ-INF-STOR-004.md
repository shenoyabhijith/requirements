# Requirement: REQ-INF-STOR-004

## Title

NVMe-oF over RoCEv2 Support with GPUDirect Storage for Low-Latency Access

## Requirement Statement

The network infrastructure **SHALL** support NVMe-oF over RoCEv2 on 100% of GPU inference nodes and **SHALL** support direct GPU-to-storage DMA (commonly marketed as GPUDirect Storage) such that end-to-end read latency for a 4 KB block from a GPU inference node to the parallel filesystem does not exceed 20 microseconds under an otherwise-unloaded fabric.

## Rationale

The cache miss path from an inference node to shared NVMe storage must not dominate request latency; a 20 microsecond end-to-end target keeps the storage fetch small compared to typical GPU compute per token and avoids storage becoming a first-order contributor to time-to-first-token. NVMe-oF over RoCEv2 is the transport that achieves this latency class over a network, and bypassing the CPU with direct GPU DMA removes a bounce-buffer copy that would otherwise add tens of microseconds plus jitter. Requiring both together ensures the capability is present end-to-end rather than only on the fabric or only on the endpoint.

## Category

- **Domain:** Storage Networking
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport | NVMe-oF over RoCEv2 |
| Direct GPU DMA | Direct GPU-to-storage DMA (GPUDirect Storage or equivalent capability) |
| Maximum 4 KB read latency | 20 microseconds or less, end-to-end, otherwise-unloaded fabric |
| Coverage | 100% of GPU inference compute nodes |
| Loss expectation | Lossless RoCEv2 per the backend fabric PFC and ECN configuration |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates NVMe-oF over RoCEv2 with direct GPU DMA on all GPU inference nodes and measures end-to-end 4 KB read latency of 20 microseconds or less on an otherwise-unloaded fabric.
2. **Partial Compliance:** Vendor supports NVMe-oF over RoCEv2 but direct GPU DMA is unavailable, coverage is partial, or measured latency exceeds 20 microseconds.
3. **Non-Compliance:** Vendor does not support NVMe-oF over RoCEv2; storage access requires a CPU-mediated IP data path.

## Dependencies

- REQ-INF-STOR-001

## References

- NVMe-oF Specification (NVM Express over Fabrics)
- IBTA RoCEv2 Specification
- IEEE 802.1Qbb (Priority-based Flow Control)
- RFC 3168 (ECN)
- `research/topics/storage-networking-checkpoints.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
