# Topic Brief: Rail-Optimized Topologies

## Why It Matters

Rail-optimized designs are the dominant topology for large GPU clusters because they
align the network with repeated GPU/NIC communication patterns and reduce the scale
burden on the spine tier. Students need to understand the concept well enough to write
requirements about outcomes rather than copying vendor topology language.

## Basic Concept

A rail is a dedicated network plane that connects the same NIC position (GPU index)
across many GPU compute nodes. In a DGX H100 with 8 GPUs and 8 backend NICs, GPU-0's
NIC across all servers connects to a dedicated set of leaf switches — that is Rail 0.
GPU-1's NIC connects to a separate set of leaf switches — Rail 1. This creates 8
parallel network planes spanning the cluster.

## Quantitative Design Points

### Oversubscription Ratios by Tier

| Tier | Standard Ratio | Notes |
|------|---------------|-------|
| GPU-to-leaf (access) | **1:1 (non-blocking)** | Mandatory for training; standard for inferencing |
| Leaf-to-spine (aggregation) | **1:1 to 2:1** | 1:1 for max performance; 2:1 with good job scheduling |
| Spine-to-core (inter-pod) | **2:1 to 4:1** | Acceptable because inter-pod traffic is lighter |

### DGX SuperPOD Scalable Unit (SU) Reference

- 32 DGX H100 servers = 256 GPUs per Scalable Unit
- 8 leaf switches per SU (one per rail), each with 32 downlink x 400G and 32
  uplink x 400G
- Aggregate fabric bandwidth per SU: 102.4 Tbps
- Up to 8 SUs per pod (2,048 GPUs)
- Rail-optimized designs achieve ~95% scaling efficiency for dense transformer
  model training

### Failure Domain Benefits

- A switch failure in rail topology affects only GPUs at that rail position, not
  entire servers — yielding small, predictable failure domains
- At 20,000 GPUs, hardware failures occur approximately every 1-2 hours; small
  failure domains minimize the blast radius
- Production clusters target mean time to recovery (MTTR) of 12 minutes or less

## Training vs. Inferencing Considerations

| Aspect | Training | Inferencing |
|--------|----------|------------|
| Rail oversubscription (GPU-to-leaf) | 1:1 mandatory | 1:1 standard |
| Keyword strength | SHALL (rail alignment is critical) | SHOULD (preferred but alternatives exist) |
| Failure impact | Entire multi-node job may need restart | Individual requests rerouted |
| Leaf-to-spine ratio | 1:1 strongly preferred | 2:1 acceptable with affinity scheduling |

## Tradeoffs to Think About

- Simpler scaling and lower switch count in some designs
- Stronger dependence on consistent rail planning and failure-domain design
- Possible differences between backend and frontend network structure
- Need for explicit testing of rail-to-rail balance and failure behavior

## Requirement Angles Students Can Write

- Conditions under which rail-optimized topology is required or preferred
- Maximum oversubscription allowed within a rail (1:1 at GPU-to-leaf)
- Isolation between rails and failure containment expectations
- Acceptance tests that prove rail balance and scale-out behavior
- MTTR targets for single-component failures within a rail

## Categories Most Affected

- `01-network-topology`
- `02-gpu-interconnect`
- `03-spine-leaf-architecture`
- `15-high-availability`
- `20-performance-testing`

## Useful Cross-Checks

- Does the topology requirement align with switching-fabric bandwidth targets?
- Does the HA strategy describe what happens when a rail fails?
- Does performance testing include rail-aware validation?
- Are MTTR targets consistent with fault isolation requirements?
