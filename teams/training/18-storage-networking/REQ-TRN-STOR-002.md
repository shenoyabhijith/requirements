# Requirement: REQ-TRN-STOR-002

## Title

Maximum Synchronous Checkpoint Write Duration

## Requirement Statement

The network infrastructure **SHALL** complete a full synchronous checkpoint for any model of up to 1 trillion parameters in 30 seconds or less of wall-clock time, measured end-to-end from the start of the checkpoint write on the first GPU compute node to durable persistence confirmation from the parallel filesystem for the last node.

## Rationale

Checkpoint duration is GPU-idle time during a synchronous checkpoint and therefore a direct tax on training throughput; a 30 second bound caps that tax to under 2% of a 30-minute checkpoint interval, which is the commonly accepted budget for input/output overhead. Specifying a wall-clock ceiling alongside the aggregate bandwidth target prevents the failure mode where a vendor meets the bandwidth number only in a micro-benchmark that excludes filesystem commit or fabric-wide synchronization. End-to-end measurement including durability confirmation is what users actually pay for in lost work when a failure occurs mid-checkpoint.

## Category

- **Domain:** Storage Networking
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum checkpoint duration | 30 seconds or less, wall-clock |
| Model scale reference | Up to 1 trillion parameters |
| Measurement boundary | First-node write start to last-node durability confirmation |
| Checkpoint mode | Synchronous (asynchronous checkpoints may qualify only if durability is confirmed before the window closes) |
| Fabric load | Production-representative background load |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates end-to-end synchronous checkpoint completion in 30 seconds or less for a 1-trillion-parameter model, with durability confirmed by the parallel filesystem on every node.
2. **Partial Compliance:** Vendor completes the checkpoint within 30 seconds only without durability confirmation, or completes it in between 30 and 60 seconds with durability confirmation.
3. **Non-Compliance:** End-to-end checkpoint duration exceeds 60 seconds, or durability confirmation is not available in the measurement.

## Dependencies

- REQ-TRN-STOR-001

## References

- IEEE 802.1Qbb (Priority-based Flow Control for lossless storage transport)
- IEEE 802.1Qaz (Enhanced Transmission Selection for storage traffic scheduling)
- SNIA NVMe-oF Transport Binding Specifications
- NVMe-oF Specification (NVM Express over Fabrics)
- POSIX I/O and MPI-IO
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
