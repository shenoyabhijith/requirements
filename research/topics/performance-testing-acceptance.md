# Topic Brief: Performance Testing and Acceptance Criteria

## Why It Matters

Without defined acceptance tests, there is no objective way to verify that the
network meets its specifications. AI fabrics require testing at multiple layers —
from per-switch RFC 2544 benchmarks to cluster-wide NCCL collective validation —
because synthetic forwarding tests alone do not capture behavior under real
collective communication patterns.

## Core Design Elements

- Layer 1–3 testing: RFC 2544 (throughput, latency, frame loss, back-to-back
  burst, system recovery, system reset) validates per-switch and per-link
  performance; RFC 2889 extends to LAN switch many-to-one and mesh patterns
- RDMA testing: ib_send_bw and ib_read_lat (perftest suite) validate per-link
  RDMA bandwidth and latency
- NCCL benchmarks (all_reduce_perf, all_gather_perf, reduce_scatter_perf):
  validate GPU-to-GPU communication across the fabric; bus bandwidth is the key
  metric, targeting ≥ 90% of theoretical link speed at small scale
- Job Completion Time (JCT): the ultimate acceptance metric; MLPerf Training
  provides standardized benchmarks with defined convergence targets; network
  overhead should be < 15% of compute-only time
- Sustained stability: 24–72 hour continuous NCCL runs with zero errors and no
  performance degradation
- Failure resilience testing: link/switch failure during NCCL run with recovery
  < 5 seconds and job continuation
- Post-FEC BER: < 1e-13 per IEEE 802.3df

## Requirement Angles Students Can Write

- per-switch validation: line-rate throughput and latency targets per RFC 2544
- fabric-level forwarding: zero loss at ≥ 90% load with all ECMP paths active
- RDMA connectivity: link-speed bandwidth and < 5 us RDMA latency
- NCCL bus bandwidth targets at pod scale and full cluster scale
- sustained stability test duration and pass criteria
- failure resilience test scenarios and recovery time limits
- JCT benchmark and maximum acceptable network overhead
- acceptance test matrix with clear pass/fail criteria per test phase

## Common Mistakes

- relying solely on RFC 2544 without application-layer (NCCL) validation
- specifying throughput targets without defining the traffic pattern (unicast,
  incast, all-to-all)
- omitting failure resilience testing from acceptance criteria
- setting NCCL bandwidth targets without specifying message size and GPU count

## Categories Most Affected

- `20-performance-testing`
- `04-switching-fabric`
- `09-rdma-transport`
- `15-high-availability`

## Standards and References

- RFC 2544 (Network Device Benchmarking)
- RFC 2889 (LAN Switch Benchmarking)
- RFC 9411 (Security Device Benchmarking)
- IEEE 802.3df-2024 (post-FEC BER requirements)
- MLCommons MLPerf Training (mlcommons.org)
- NVIDIA NCCL Tests (github.com/NVIDIA/nccl-tests)
- Ultra Ethernet Consortium 1.0 (compliance testing framework)
