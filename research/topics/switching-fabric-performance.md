# Topic Brief: Switching Fabric Performance

## Why It Matters

The switching fabric determines per-hop latency, maximum throughput, and burst
absorption capacity. Undersized buffers or high per-hop latency directly degrade
distributed training throughput by triggering PFC pauses and DCQCN rate throttling
during collective operations.

## Core Design Elements

- Bisection bandwidth: a non-blocking Clos provides full bisection bandwidth,
  meaning any permutation traffic pattern can be sustained at line rate
- Cut-through switching delivers 500–750 ns port-to-port latency; store-and-forward
  adds 1–2 us per hop — across a 4-hop path, cut-through saves 3–5 us end-to-end
- Buffer depth is the most critical switch characteristic for AI workloads:
  all-reduce barriers cause periodic incast where many flows converge on one
  egress port simultaneously
- Leaf switch minimum shared buffer: 64 MB, recommended 128 MB+; spine switch
  minimum: 256 MB, recommended 500 MB+ for 800G fabrics
- Current-generation switches: 64 x 800GbE (51.2 Tbps); next-generation:
  102.4 Tbps with co-packaged optics
- Line-rate forwarding with zero packet loss under defined incast test conditions

## Requirement Angles Students Can Write

- minimum per-switch bisection bandwidth at each tier
- maximum port-to-port switching latency (cut-through and store-and-forward)
- minimum shared packet buffer depth for leaf and spine switches
- zero packet loss under specified incast ratios (e.g., 128:1)
- minimum per-port line rate (400G baseline, 800G target)
- FEC requirement and post-FEC BER threshold (< 1e-13 per IEEE 802.3df)

## Common Mistakes

- specifying aggregate switch capacity without per-port line-rate requirements
- ignoring buffer depth — shallow-buffered switches can degrade cluster training
  throughput by 20–40% under incast
- setting latency targets without specifying measurement conditions (load level,
  frame size)
- failing to distinguish leaf-tier and spine-tier switch requirements

## Categories Most Affected

- `04-switching-fabric`
- `03-spine-leaf-architecture`
- `08-congestion-management`
- `20-performance-testing`

## Standards and References

- IEEE 802.3df-2024 (800GbE PHY, 8 lanes x 106.25G PAM4)
- IEEE 802.3dj (1.6TbE, expected July 2026)
- IEEE 802.1Qbb (PFC)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- RFC 3168 (ECN)
- DCQCN (Data Center QCN for RoCEv2 congestion control)
