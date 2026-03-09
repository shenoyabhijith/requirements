# Topic Brief: Adaptive Routing and Load Balancing

## Why It Matters

AI traffic patterns include large elephant flows, synchronized collective operations,
and bursty demand that can overload static hash-based path selection. Requirements in
this area determine whether the fabric keeps utilization balanced under real workload
conditions instead of only under ideal test cases.

## Core Design Questions

- Is ECMP alone sufficient for the workload pattern?
- Does the fabric need congestion-aware path selection?
- What telemetry is required to verify path balance and hotspot behavior?
- How quickly should the network adapt to changing congestion conditions?

## Requirement Angles Students Can Write

- minimum path diversity across the spine tier
- fairness of traffic distribution across equal-cost paths
- adaptive routing support under training or inferencing workloads
- visibility into per-path utilization, imbalance, and convergence behavior

## Inferencing vs Training

- Inferencing should emphasize predictable latency and limited outliers
- Training should emphasize balanced use of available paths for sustained large flows

## Categories Most Affected

- `05-routing-protocols`
- `06-load-balancing`
- `08-congestion-management`
- `12-monitoring-telemetry`
- `20-performance-testing`

## Standards and References to Consider

- IETF RFC 7938 for large-scale datacenter routing patterns
- repository blueprint summaries describing ECMP and adaptive-routing designs
