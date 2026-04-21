# Requirement: REQ-TRN-STOR-004

## Title

Checkpoint Restore Bandwidth for Bounded Job Restart Window

## Requirement Statement

The network infrastructure **SHALL** sustain an aggregate checkpoint restore bandwidth of at least 1 TB/s, which is at least 1.2 times the checkpoint write bandwidth specified in REQ-TRN-STOR-001, measured during a full-cluster restore of a model of up to 1 trillion parameters from the parallel filesystem to GPU compute node memory.

## Rationale

Restart time after a training-job failure is a direct function of restore bandwidth, and at 20,000-GPU scale the cost of every extra minute of restart is significant deferred training throughput. Sizing restore bandwidth to at least 1.2 times write bandwidth reflects two operational realities: the read-path from the parallel filesystem typically has greater headroom than the write-path, and bounding restart time keeps the mean time to recovery from checkpoint-recoverable failures short enough that periodic checkpoints are worth the input/output cost. Specifying restore separately from write is necessary because the two paths traverse different filesystem code, different caches, and different fabric utilization patterns.

## Category

- **Domain:** Storage Networking
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Aggregate restore bandwidth | 1 TB/s or greater, sustained |
| Ratio to write bandwidth | At least 1.2 times REQ-TRN-STOR-001 aggregate write bandwidth |
| Model scale reference | Up to 1 trillion parameters |
| Measurement condition | Full-cluster synchronous restore from parallel filesystem to GPU compute node memory |
| Fabric load | Measured on a production-representative fabric |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via benchmark, 1 TB/s or greater aggregate sustained restore bandwidth and confirms the 1.2 times ratio relative to the measured checkpoint write bandwidth.
2. **Partial Compliance:** Vendor achieves at least checkpoint-write bandwidth on restore but does not reach 1.2 times the write rate, or meets the target only on a dedicated storage fabric.
3. **Non-Compliance:** Restore bandwidth is below the measured checkpoint write bandwidth, or no full-cluster restore benchmark is provided.

## Dependencies

- REQ-TRN-STOR-001

## References

- IEEE 802.3 (Ethernet, for high-speed restore transport)
- IEEE 802.1Qbb (Priority-based Flow Control for lossless storage transport)
- SNIA NVMe-oF Transport Binding Specifications
- NVMe-oF Specification (NVM Express over Fabrics)
- IBTA RoCEv2 Specification
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
