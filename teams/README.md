# Teams

This directory contains the two student work areas:

- [inferencing](./inferencing) for the inferencing team
- [training](./training) for the training team

Start in the team path that matches your assignment. The inferencing and training
teams use the same 20 category folders, but the requirements written inside those
folders are different because the workloads are different.

## Shared Category List

These categories exist under both `teams/inferencing/` and `teams/training/`:

1. `01-network-topology`
2. `02-gpu-interconnect`
3. `03-spine-leaf-architecture`
4. `04-switching-fabric`
5. `05-routing-protocols`
6. `06-load-balancing`
7. `07-quality-of-service`
8. `08-congestion-management`
9. `09-rdma-transport`
10. `10-network-security`
11. `11-out-of-band-management`
12. `12-monitoring-telemetry`
13. `13-cabling-optics`
14. `14-power-cooling`
15. `15-high-availability`
16. `16-network-automation`
17. `17-ip-addressing`
18. `18-storage-networking`
19. `19-external-connectivity`
20. `20-performance-testing`

## Student Assignments

Each student owns 5 related categories. The same grouping applies to both teams so
that paired students across teams can coordinate on shared topics.

| Role | Categories | Inferencing | Training |
|------|-----------|-------------|----------|
| Fabric & Topology | 01, 02, 03, 04, 13 | Student 1 | Student 1 |
| Transport & Performance | 05, 06, 09, 17, 20 | Student 2 | Student 2 |
| Traffic & Reliability | 07, 08, 14, 15, 18 | Student 3 | Student 3 |
| Operations & Security | 10, 11, 12, 16, 19 | Student 4 | Student 4 |

See [guides/CATEGORY-ASSIGNMENTS.md](../guides/CATEGORY-ASSIGNMENTS.md) for the
full rationale, cross-team coordination pairs, and rebalancing guidelines.

## How To Use This Directory

1. Open [inferencing](./inferencing) or [training](./training).
2. Find your name in the Student Assignments table above (or in your team README).
3. Go into your assigned category directories under the correct team path.
4. Copy [../standards/requirement-template.md](../standards/requirement-template.md) into a new uniquely named requirement file.
5. Write and validate the requirement there.

If you are unsure which team path or category you should use, stop and confirm that
before drafting a new file. Most avoidable repository mistakes come from working in
the wrong path.
