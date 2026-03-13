# Topic Brief: Spine-Leaf Fabric Design for AI Clusters

## Why It Matters

At 20,000 GPU scale, the Clos fabric topology determines GPU utilization,
latency predictability, and failure-domain boundaries. Every percentage point of
lost bisection bandwidth translates to wasted GPU cycles across the entire cluster.

## Core Design Elements

- Clos (spine-leaf) topology provides predictable hop count and uniform latency
- Two-tier (leaf-spine) scales to ~25,000 endpoints depending on switch radix;
  three-tier (leaf-spine-super-spine) may be required at 20,000+ GPUs depending on switch radix
- Non-blocking 1:1 oversubscription at the GPU-to-leaf tier is the consensus baseline
- Leaf-to-spine oversubscription of 2:1 is acceptable only when workload placement
  confines training runs within pods; spine-to-super-spine may be 2:1 to 4:1
- Switch radix drives fabric sizing: with radix R, a three-tier non-blocking Clos
  supports R^3/8 endpoints (e.g., R=64 yields ~32,768; R=128 yields ~262,144)
- ECMP across all tiers distributes load; path count equals spine count per stage

## Requirement Angles Students Can Write

- maximum oversubscription ratio at each tier (GPU-to-leaf, leaf-to-spine,
  spine-to-super-spine)
- minimum path diversity (ECMP width) between any two leaf switches
- hop-count symmetry — all leaf-to-leaf paths within a tier traverse the same
  number of hops
- pod sizing and scale-unit definition for phased deployment
- super-spine requirements when the fabric exceeds single-pod scale

## Common Mistakes

- specifying "non-blocking" without defining the tier and traffic pattern
- conflating oversubscription at different tiers (GPU-to-leaf vs. leaf-to-spine)
- ignoring three-tier considerations at 20,000 GPU scale
- failing to coordinate topology requirements with HA failure-domain containment

## Categories Most Affected

- `01-network-topology`
- `03-spine-leaf-architecture`
- `04-switching-fabric`
- `15-high-availability`
- `20-performance-testing`

## Standards and References

- IEEE 802.3df-2024 (800GbE PHY)
- IEEE 802.3dj (1.6TbE, expected July 2026)
- RFC 2992 (ECMP analysis)
- OCP ESUN (Ethernet for Scale-Up Networking)
- Vendor blueprints in `research/blueprints/` for radix and tier examples
