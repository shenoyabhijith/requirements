# Topic Brief: Storage Networking for AI Workloads

## Why It Matters

Storage is the most commonly under-specified network in AI clusters. Slow storage
can leave GPUs only 30% utilized; optimized storage pushes utilization above 90%.
Checkpoint bandwidth directly determines how much training work is lost on failure
and how much GPU time is consumed by I/O overhead.

## Core Design Elements

- Checkpoint sizing: each parameter requires ~10 bytes in a checkpoint during
  training (2 bytes BF16 + 8 bytes optimizer state); a 1T-parameter model
  checkpointing every 30 minutes needs ~845 GB/s aggregate bandwidth
- Checkpoint frequency trade-off: every 30–60 minutes is typical; asynchronous
  writes overlap I/O with compute to minimize GPU idle time
- Parallel filesystems: Lustre (maximum sequential throughput), GPFS/Spectrum
  Scale (better metadata handling), WekaFS (optimized for mixed AI I/O patterns)
- NVMe-oF over RoCEv2: extends PCIe-level latency (5–7 us) across the network;
  GPUDirect Storage enables direct GPU-to-storage DMA bypassing the CPU
- Storage traffic isolation: dedicated DSCP class, separate from RDMA compute
  traffic; optional physical separation via dedicated storage fabric
- Dataset loading: sequential large-block reads for training data; local NVMe
  caching reduces repeated reads from shared storage

## Requirement Angles Students Can Write

- storage network bandwidth per node (minimum 100 Gb/s recommended)
- checkpoint write bandwidth and maximum acceptable checkpoint duration
- storage traffic isolation from backend GPU compute traffic (DSCP class, VRF,
  or physical separation)
- NVMe-oF / RoCEv2 support for storage access
- parallel filesystem performance targets (sequential read/write throughput)
- GPUDirect Storage support for direct GPU-to-storage data movement
- dataset loading bandwidth and caching strategy

## Common Mistakes

- omitting checkpoint bandwidth requirements — the most common storage gap in
  AI network specifications
- sharing a single lossless priority between RDMA compute and storage traffic,
  causing head-of-line blocking during checkpoint windows
- specifying storage bandwidth per cluster instead of per node
- ignoring the I/O pattern difference between checkpoint writes (large sequential)
  and dataset loading (potentially small random)

## Categories Most Affected

- `18-storage-networking`
- `07-quality-of-service`
- `09-rdma-transport`
- `20-performance-testing`

## Standards and References

- NVMe-oF Specification (NVM Express over Fabrics)
- IEEE 802.1Qbb (PFC for lossless storage transport)
- RFC 3168 (ECN)
- RoCEv2 (InfiniBand Trade Association)
- POSIX I/O and MPI-IO (parallel filesystem access standards)
