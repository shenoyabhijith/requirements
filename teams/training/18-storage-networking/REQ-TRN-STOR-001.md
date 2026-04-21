# Requirement: REQ-TRN-STOR-001

## Title

Aggregate Checkpoint Write Bandwidth for Trillion-Parameter Models

## Requirement Statement

The network infrastructure **SHALL** sustain an aggregate checkpoint write bandwidth of at least 845 GB/s from GPU compute nodes to the parallel filesystem, measured during a synchronous checkpoint of a model with up to 1 trillion parameters at an approximate rate of 10 bytes per parameter.

## Rationale

Checkpoint bandwidth directly determines how much GPU time is consumed by input/output overhead and bounds the amount of training work at risk between checkpoints. At 10 bytes per parameter (2 bytes BF16 plus 8 bytes optimizer state), a 1 trillion parameter model produces approximately 10 TB of checkpoint data, and 845 GB/s is the aggregate rate required to complete that write in roughly 12 seconds, which is small relative to a 30-minute checkpoint interval. Specifying the aggregate bandwidth target explicitly is the single most important control for preventing storage from becoming the bottleneck that caps GPU utilization below 90%.

## Category

- **Domain:** Storage Networking
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Aggregate write bandwidth | 845 GB/s or greater, sustained |
| Model scale reference | Up to 1 trillion parameters at approximately 10 bytes per parameter |
| Measurement condition | Synchronous full-cluster checkpoint |
| Direction | Write path, GPU compute node to parallel filesystem |
| Fabric load | Measured on a production-representative fabric; dedicated-fabric-only results do not qualify |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via benchmark, 845 GB/s or greater aggregate sustained checkpoint write bandwidth from the full set of GPU compute nodes to the parallel filesystem on a production-representative fabric.
2. **Partial Compliance:** Vendor meets 845 GB/s only on a dedicated storage fabric or only in a peak-versus-sustained measurement, or aggregate bandwidth is between 70% and 100% of the target.
3. **Non-Compliance:** Aggregate sustained checkpoint write bandwidth is below 70% of 845 GB/s, or the vendor specifies only per-node bandwidth with no aggregate test.

## Dependencies

- None

## References

- IEEE 802.3 (Ethernet, for high-speed storage transport)
- IEEE 802.1Qbb (Priority-based Flow Control for lossless storage transport)
- SNIA NVMe-oF Transport Binding Specifications
- IBTA RoCEv2 Specification
- NVMe-oF Specification (NVM Express over Fabrics)
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
