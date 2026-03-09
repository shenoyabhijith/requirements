# Cross-Team Coordination Guide

Inferencing and training are separate teams, but they are building one coherent RFP.
Use this guide when a requirement touches shared infrastructure or shared assumptions.

## Coordinate Early On These Topics

- `01-network-topology`
- `03-spine-leaf-architecture`
- `13-cabling-optics`
- `14-power-cooling`
- `15-high-availability`
- `19-external-connectivity`
- `20-performance-testing`

These categories often define assumptions that ripple into other categories.

## Coordination Rules

1. Agree on shared physical assumptions before writing detailed category requirements
2. Use dependencies to show where one requirement relies on another team's assumption
3. If the teams intentionally diverge, say why in the rationale
4. Do not edit the other team's requirement file without coordinating first
5. Record the agreed assumption in both affected requirements

## Recommended Meeting Cadence

- Early drafting: one short sync between paired category owners
- Mid-project: one cross-team consistency review
- Final assembly: one shared review of topology, resilience, external connectivity, and acceptance testing

## Suggested Coordination Pairs

| Inferencing Owner | Training Owner | Topics to Compare |
|-------------------|----------------|-------------------|
| Topology/Fabric | Topology/Fabric | pods, rails, scale units, oversubscription |
| Transport/Performance | Transport/Performance | RDMA, ECMP, adaptive routing, benchmarks |
| Traffic/Reliability | Traffic/Reliability | QoS, congestion, HA, storage impact |
| Operations/Security | Operations/Security | automation, telemetry, OOB, security controls |

## Shared Decision Log Template

Use this lightweight format in notes or commit messages when needed:

```text
Decision:
Applies to:
Teams involved:
Why it matters:
Affected REQ-IDs:
Follow-up action:
```

## When Divergence Is Correct

Divergence is expected when the workload is materially different. Good examples:

- inferencing emphasizes tail latency and time to first token
- training emphasizes all-reduce throughput and job completion time
- inferencing may need stronger north-south service exposure
- training may need stronger checkpoint and dataset movement requirements

If divergence is intentional, make it explicit rather than leaving the contradiction implicit.
