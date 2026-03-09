# Topic Brief: High Availability and Fast Convergence for AI Fabrics

## Why It Matters

A single switch failure in a 1,024-GPU training job idles all 1,023 remaining GPUs
until recovery. At 150,000+ GPU scale, hardware failures occur multiple times per
day. Long-running training jobs (days to weeks) are particularly vulnerable — every
interruption wastes compute, energy, and time.

## Core Design Elements

- Failure domain hierarchy: NIC/port → TOR/leaf → rail → pod → spine → super-spine;
  each level should contain failures to the smallest possible GPU set
- N+1 spine redundancy: deploy one extra spine so a single failure does not reduce
  capacity below acceptable thresholds
- Dual-homed leaf switches and multi-rail GPU connectivity provide path diversity
- BFD (50–300 ms detection) triggers BGP reconvergence; BGP PIC provides sub-50 ms
  prefix-independent failover
- ECMP consistent hashing: only flows using a failed path are rehashed, minimizing
  disruption to in-flight collectives
- Graceful Restart (RFC 4724) allows forwarding continuity during BGP process
  restarts; Nonstop Routing (NSR) with dual control planes avoids neighbor
  dependency
- Hitless upgrades (ISSU): switch software upgrades with zero forwarding disruption
  — critical when upgrading hundreds of switches during multi-day training runs
- Total failover target: < 1 second for any single link or switch failure;
  sub-200 ms is achievable with BFD + PIC

## Requirement Angles Students Can Write

- failure domain containment boundaries (rail, pod, spine tier)
- N+1 redundancy at each fabric tier
- maximum failover time for single link and single switch failures
- hitless software upgrade capability with zero forwarding disruption
- Graceful Restart or NSR support for control-plane resilience
- BFD timer requirements for fast failure detection
- ECMP consistent hashing to minimize flow disruption during reconvergence
- planned-maintenance impact limits (max affected GPUs, max duration)

## Common Mistakes

- specifying availability targets (e.g., 99.999%) without defining failure
  scenarios and recovery mechanisms
- ignoring the interaction between BFD and Graceful Restart — BFD can tear down
  sessions before GR completes
- treating all fabric tiers as having the same redundancy requirement
- failing to test failover behavior under realistic AI traffic patterns

## Categories Most Affected

- `15-high-availability`
- `05-routing-protocols`
- `01-network-topology`
- `03-spine-leaf-architecture`
- `20-performance-testing`

## Standards and References

- RFC 4724 (Graceful Restart for BGP)
- RFC 5880/5881 (BFD)
- RFC 7911 (BGP Add-Paths for PIC)
- draft-ietf-rtgwg-bgp-pic (BGP Prefix Independent Convergence)
- Ultra Ethernet Consortium 1.0 (resilience features)
